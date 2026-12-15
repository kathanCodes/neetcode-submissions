"""Regenerate README.md: a solutions index with live test results.

Run after adding submissions (CI does this automatically on every push):

    python scripts/build_readme.py           # rewrite README.md
    python scripts/build_readme.py --check   # exit 1 if README.md is out of date
"""

from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))

from harness import PROBLEMS, run_all  # noqa: E402

# NeetCode roadmap topics, in roadmap order.
TOPICS = {
    "Arrays & Hashing": [
        "duplicate-integer",
        "is-anagram",
        "two-integer-sum",
        "anagram-groups",
        "top-k-elements-in-list",
        "string-encode-and-decode",
        "products-of-array-discluding-self",
        "valid-sudoku",
        "longest-consecutive-sequence",
    ],
    "Two Pointers": [
        "is-palindrome",
        "two-integer-sum-ii",
        "three-integer-sum",
        "max-water-container",
        "trapping-rain-water",
    ],
    "Sliding Window": [
        "buy-and-sell-crypto",
        "longest-substring-without-duplicates",
        "longest-repeating-substring-with-replacement",
        "permutation-string",
    ],
    "Stack": [
        "validate-parentheses",
        "minimum-stack",
        "evaluate-reverse-polish-notation",
        "daily-temperatures",
        "car-fleet",
        "largest-rectangle-in-histogram",
    ],
    "Binary Search": [
        "binary-search",
        "search-2d-matrix",
        "eating-bananas",
        "find-minimum-in-rotated-sorted-array",
        "find-target-in-rotated-sorted-array",
    ],
    "Linked List": ["reverse-a-linked-list", "merge-two-sorted-linked-lists", "linked-list-cycle-detection"],
}
DIFFICULTY_BADGE = {"Easy": "🟢 Easy", "Medium": "🟡 Medium", "Hard": "🔴 Hard"}
LANG_ORDER = ["Python", "C++"]
REPO = "kathanCodes/neetcode-submissions"


def link(path: Path) -> str:
    return quote(path.relative_to(ROOT).as_posix())


def build() -> str:
    results = run_all()
    by_problem = defaultdict(list)
    for r in results:
        by_problem[r.problem].append(r)

    listed = {slug for slugs in TOPICS.values() for slug in slugs}
    other = sorted(set(by_problem) - listed)
    topics = dict(TOPICS)
    if other:
        topics["Other"] = other

    difficulties = Counter(PROBLEMS[p]["difficulty"] for p in by_problem if p in PROBLEMS)
    languages = Counter(r.language for r in results)
    tested = [r for r in results if r.problem in PROBLEMS]
    passing = sum(r.ok for r in tested)

    lines = [
        "# NeetCode Solutions",
        "",
        f"[![Tests](https://github.com/{REPO}/actions/workflows/ci.yml/badge.svg)]"
        f"(https://github.com/{REPO}/actions/workflows/ci.yml)",
        f"![Problems](https://img.shields.io/badge/problems-{len(by_problem)}-blue)",
        f"![Submissions passing](https://img.shields.io/badge/submissions%20passing-{passing}%2F{len(tested)}-"
        f"{'brightgreen' if passing == len(tested) else 'orange'})",
        "",
        "My solutions to the [NeetCode](https://neetcode.io/roadmap) interview-preparation problems, in Python and C++,"
        " synced automatically from NeetCode.io. Every submission is checked by an automated test harness.",
        "",
        "| | Problems | | Submissions |",
        "| --- | ---: | --- | ---: |",
    ]
    rows = [
        (f"🟢 Easy | {difficulties['Easy']}", f"Python | {languages['Python']}"),
        (f"🟡 Medium | {difficulties['Medium']}", f"C++ | {languages['C++']}"),
        (f"🔴 Hard | {difficulties['Hard']}", f"**Passing tests** | **{passing}/{len(tested)}**"),
    ]
    lines += [f"| {a} | {b} |" for a, b in rows]
    lines += ["", "## Solutions", ""]

    number = 0
    for topic, slugs in topics.items():
        present = [s for s in slugs if s in by_problem]
        if not present:
            continue
        lines += [
            f"### {topic}",
            "",
            "| # | Problem | Difficulty | Solutions | Tests |",
            "| ---: | --- | --- | --- | :---: |",
        ]
        for slug in present:
            number += 1
            spec = PROBLEMS.get(slug, {"title": slug, "difficulty": "?"})
            subs = sorted(by_problem[slug], key=lambda r: (LANG_ORDER.index(r.language), sub_number(r.path)))
            files = " · ".join(f"[{r.language} #{sub_number(r.path)}]({link(r.path)})" for r in subs)
            ok = sum(r.ok for r in subs)
            if slug not in PROBLEMS:
                status = "➖ no tests yet"
            else:
                status = "✅" if ok == len(subs) else f"⚠️ {ok}/{len(subs)}"
            title = f"[{spec['title']}](https://neetcode.io/problems/{slug})"
            lines.append(
                f"| {number} | {title} | {DIFFICULTY_BADGE.get(spec['difficulty'], '')} | {files} | {status} |"
            )
        lines.append("")

    lines += [
        "## How it works",
        "",
        "- **Sync:** NeetCode's GitHub integration commits each submission to "
        "`Data Structures & Algorithms/<problem>/submission-<n>.<ext>`. Submissions are kept exactly as submitted.",
        "- **Tests:** [`tests/problems.py`](tests/problems.py) holds test cases for every problem."
        " [`tests/harness.py`](tests/harness.py) runs each Python submission in its own process and compiles each"
        " C++ submission into a generated test driver, with a time limit for both.",
        "- **CI:** on every push (including NeetCode syncs), GitHub Actions runs the tests and regenerates this"
        " README with [`scripts/build_readme.py`](scripts/build_readme.py).",
        "",
        "## Run the tests",
        "",
        "```bash",
        "pip install -r requirements-dev.txt",
        "pytest -n auto                    # every submission + harness self-tests",
        "python tests/harness.py           # readable pass/fail summary",
        "```",
        "",
        "Full instructions: [SETUP.md](SETUP.md) · Project report: [docs/REPORT.md](docs/REPORT.md)",
        "",
        "## License",
        "",
        "[MIT](LICENSE). Problem statements belong to [NeetCode](https://neetcode.io) and are not included here.",
        "",
        "---",
        "",
        "*This README is generated by `scripts/build_readme.py`. Edit the script, not this file.*",
        "",
    ]
    return "\n".join(lines)


def sub_number(path: Path) -> int:
    return int(path.stem.split("-")[-1])


def main() -> int:
    content = build()
    readme = ROOT / "README.md"
    if "--check" in sys.argv:
        if readme.read_text() != content:
            print("README.md is out of date: run python scripts/build_readme.py")
            return 1
        return 0
    readme.write_text(content)
    print(f"Wrote {readme.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
