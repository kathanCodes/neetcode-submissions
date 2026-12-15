"""Test harness for NeetCode submissions (Python and C++).

Finds every submission file, runs it against the cases in problems.py and
reports which pass. Used by the pytest suite and by scripts/build_readme.py.

    python tests/harness.py            # print a summary
    python tests/harness.py --json     # machine-readable results
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from problems import PROBLEMS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "Data Structures & Algorithms"
TIMEOUT = 10  # seconds per submission
LANGUAGES = {".py": "Python", ".cpp": "C++"}


@dataclass
class Result:
    path: Path
    problem: str
    language: str
    passed: int = 0
    total: int = 0
    failures: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.total > 0 and self.passed == self.total

    @property
    def name(self) -> str:
        return f"{self.problem}/{self.path.name}"


def submissions() -> list[Path]:
    return sorted(p for p in SOLUTIONS.glob("*/submission-*") if p.suffix in LANGUAGES)


# ── comparison ──────────────────────────────────────────────────────────────


def normalise(value, mode: str):
    if mode == "unordered":
        return sorted(value)
    if mode == "groups":
        return sorted(sorted(group) for group in value)
    return value


def check(problem: str, outputs: list[dict], result: Result) -> None:
    spec = PROBLEMS[problem]
    mode = spec.get("compare", "exact")
    result.total = len(spec["cases"])
    for (args, expected), out in zip(spec["cases"], outputs, strict=True):
        if "error" in out:
            result.failures.append(f"input {short(args)}: {out['error']}")
            continue
        try:
            same = normalise(out["output"], mode) == normalise(expected, mode)
        except TypeError:
            same = False
        if same:
            result.passed += 1
        else:
            result.failures.append(f"input {short(args)}: expected {short(expected)}, got {short(out['output'])}")


def short(value, limit: int = 80) -> str:
    text = json.dumps(value)
    return text if len(text) <= limit else text[: limit - 1] + "…"


# ── Python ──────────────────────────────────────────────────────────────────


def run_python(path: Path, problem: str) -> Result:
    result = Result(path, problem, "Python")
    runner = Path(__file__).parent / "_py_runner.py"
    try:
        proc = subprocess.run(
            [sys.executable, "-I", str(runner), str(path), problem],
            capture_output=True,
            text=True,
            timeout=TIMEOUT,
        )
    except subprocess.TimeoutExpired:
        result.total = len(PROBLEMS[problem]["cases"])
        result.failures.append(f"timed out after {TIMEOUT}s")
        return result
    return finish(result, problem, proc.stdout, proc.stderr)


# ── C++ ─────────────────────────────────────────────────────────────────────

CPP_PRELUDE = r"""
#include <bits/stdc++.h>
using namespace std;

struct ListNode {
    int val; ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

static ListNode* build(const vector<int>& v, int pos = -1) {
    ListNode dummy; ListNode* tail = &dummy; vector<ListNode*> nodes;
    for (int x : v) { tail->next = new ListNode(x); tail = tail->next; nodes.push_back(tail); }
    if (pos >= 0 && !nodes.empty()) tail->next = nodes[pos];
    return dummy.next;
}

// Results go to their own file, so debug output printed by a submission can't mix in.
static ofstream R;
static void out(int x) { R << x; }
static void out(long long x) { R << x; }
static void out(bool x) { R << (x ? "true" : "false"); }
static void out(char c) { R << '"' << c << '"'; }
static void out(const string& s) {
    R << '"';
    for (char c : s) { if (c == '"' || c == '\\') R << '\\'; R << c; }
    R << '"';
}
static void out(ListNode* n) {
    R << '['; for (int i = 0; n && i < 10000; n = n->next, ++i) { if (i) R << ','; R << n->val; } R << ']';
}
template <class T> static void out(const vector<T>& v) {
    R << '['; for (size_t i = 0; i < v.size(); ++i) { if (i) R << ','; out(v[i]); } R << ']';
}
"""


def cpp_literal(value, cpp_type: str) -> str:
    if cpp_type.startswith("vector<"):
        inner = cpp_type[len("vector<") : -1]
        return "{" + ", ".join(cpp_literal(v, inner) for v in value) + "}"
    if cpp_type == "char":
        return "'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'"
    if cpp_type == "string":
        return json.dumps(value)
    if cpp_type == "bool":
        return "true" if value else "false"
    return str(value)


def cpp_case(spec: dict, args: list, index: int) -> str:
    kind = spec.get("kind", "method")
    lines = [f"  {{ // case {index}", "    Solution sol;"]
    if kind == "codec":
        lines.append(f"    vector<string> a0 = {cpp_literal(args[0], 'vector<string>')};")
        lines.append("    string encoded = sol.encode(a0);")
        lines.append("    out(sol.decode(encoded));")
    elif kind == "cycle":
        lines.append(f"    ListNode* a0 = build(vector<int>{cpp_literal(args[0], 'vector<int>')}, {args[1]});")
        lines.append(f"    out(sol.{spec['method']}(a0));")
    else:
        names = []
        for i, (value, cpp_type) in enumerate(zip(args, spec["cpp_args"], strict=True)):
            if cpp_type == "ListNode*":
                lines.append(f"    ListNode* a{i} = build(vector<int>{cpp_literal(value, 'vector<int>')});")
            else:
                lines.append(f"    {cpp_type} a{i} = {cpp_literal(value, cpp_type)};")
            names.append(f"a{i}")
        lines.append(f"    out(sol.{spec['method']}({', '.join(names)}));")
    lines += ['    R << "\\n" << flush;', "  }"]
    return "\n".join(lines)


def run_cpp(path: Path, problem: str) -> Result:
    result = Result(path, problem, "C++")
    spec = PROBLEMS[problem]
    result.total = len(spec["cases"])
    if not shutil.which("g++"):
        result.failures.append("g++ not installed")
        return result
    cases = "\n".join(cpp_case(spec, args, i) for i, (args, _) in enumerate(spec["cases"]))
    source = (
        f'{CPP_PRELUDE}\n#line 1 "{path.name}"\n{path.read_text()}\n\n'
        f"int main(int argc, char** argv) {{\n  R.open(argv[1]);\n{cases}\n}}\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "main.cpp", Path(tmp) / "main"
        src.write_text(source)
        build = subprocess.run(
            ["g++", "-std=c++17", "-O1", "-w", "-o", str(exe), str(src)], capture_output=True, text=True, timeout=120
        )
        if build.returncode != 0:
            first_error = next((line for line in build.stderr.splitlines() if "error" in line), build.stderr[:200])
            result.failures.append(f"does not compile: {first_error.strip()}")
            return result
        try:
            results_file = Path(tmp) / "results.txt"
            proc = subprocess.run([str(exe), str(results_file)], capture_output=True, text=True, timeout=TIMEOUT)
            stdout = results_file.read_text() if results_file.exists() else ""
        except subprocess.TimeoutExpired:
            result.failures.append(f"timed out after {TIMEOUT}s")
            return result
    outputs = []
    for line in stdout.splitlines():
        try:
            outputs.append({"output": json.loads(line)})
        except json.JSONDecodeError:
            outputs.append({"error": f"unreadable output {line[:60]!r}"})
    if len(outputs) < result.total:
        crashed_at = len(outputs)
        outputs.append({"error": f"crashed (exit code {proc.returncode})"})
        outputs += [{"error": "not run (earlier case crashed)"}] * (result.total - crashed_at - 1)
    check(problem, outputs, result)
    return result


# ── shared ──────────────────────────────────────────────────────────────────


def finish(result: Result, problem: str, stdout: str, stderr: str) -> Result:
    try:
        data = json.loads(stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError):
        result.total = len(PROBLEMS[problem]["cases"])
        result.failures.append(f"crashed: {stderr.strip().splitlines()[-1] if stderr.strip() else 'no output'}")
        return result
    if "error" in data:
        result.total = len(PROBLEMS[problem]["cases"])
        result.failures.append(data["error"])
        return result
    check(problem, data["results"], result)
    return result


def run(path: Path) -> Result:
    problem = path.parent.name
    if problem not in PROBLEMS:
        return Result(path, problem, LANGUAGES[path.suffix], failures=["no test cases defined"])
    return run_python(path, problem) if path.suffix == ".py" else run_cpp(path, problem)


def run_all() -> list[Result]:
    with ThreadPoolExecutor() as pool:
        return list(pool.map(run, submissions()))


def main() -> int:
    results = run_all()
    if "--json" in sys.argv:
        print(
            json.dumps(
                [
                    {
                        "submission": r.name,
                        "language": r.language,
                        "passed": r.passed,
                        "total": r.total,
                        "failures": r.failures,
                    }
                    for r in results
                ],
                indent=2,
            )
        )
    else:
        for r in results:
            mark = "PASS" if r.ok else "FAIL"
            print(f"{mark}  {r.passed}/{r.total}  {r.language:6}  {r.name}")
            for failure in r.failures:
                print(f"        - {failure}")
        passing = sum(r.ok for r in results)
        print(f"\n{passing}/{len(results)} submissions pass all their tests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
