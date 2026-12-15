# Automated Verification of an Algorithm-Practice Archive

**Project report** · Kathan Zula · December 2026
Repository: `kathanCodes/neetcode-submissions`

---

## Abstract

This repository archives 79 solutions (48 Python, 31 C++) to 32 problems from the NeetCode interview-preparation roadmap, synced automatically from NeetCode.io between May and August 2026. In its original form the archive had no way to show whether any solution was correct, no index of what had been solved, and a README that only described the sync feature. This report describes a test harness built around the archive without modifying any submission. It holds 123 test cases taken from the problem statements plus edge cases, runs Python submissions in isolated processes, and compiles C++ submissions into generated test drivers. All 79 submissions pass. The harness itself is verified by self-tests that confirm it detects wrong answers, exceptions, compile errors and infinite loops. A generator rebuilds the README index from the test results, and continuous integration keeps it current after every sync.

## 1. Introduction

### 1.1 Background

NeetCode.io groups classic interview problems into a roadmap of topics (arrays and hashing, two pointers, sliding window, stack, binary search, linked lists, and so on). Its GitHub integration commits each submission to a repository, building a record of practice over time.

### 1.2 Problem

An archive of submissions is only useful as evidence of skill if a reader can see what was solved and trust that the solutions work. The original repository offered neither: the README was the integration's generic text, and nothing could be run.

### 1.3 Objectives

1. Verify every submission automatically, in both languages.
2. Present the archive as a navigable, topic-ordered index.
3. Keep both up to date without manual work as new submissions arrive.
4. Never alter the submitted code, which is a historical record.

## 2. System Overview

```mermaid
flowchart LR
  NC[NeetCode.io sync] -->|commits submission-N.py / .cpp| R[(repository)]
  R --> H[tests/harness.py]
  P[tests/problems.py<br/>123 cases] --> H
  H -->|Python| PY[isolated process<br/>NeetCode prelude, 10 s limit]
  H -->|C++| CPP[generated driver<br/>g++ -std=c++17, 10 s limit]
  PY & CPP --> RES[results]
  RES --> T[pytest suite]
  RES --> B[scripts/build_readme.py] --> MD[README index]
  CI[GitHub Actions] --> T & B
```

### 2.1 Test specifications

`tests/problems.py` describes each problem: the method name, C++ parameter and return types, test cases, and a comparison mode. Three modes handle problems whose answers have no fixed order:

- `exact`: the output must match exactly.
- `unordered`: any order is accepted (Top K Frequent).
- `groups`: the order of groups and of items within them is ignored (Group Anagrams, 3Sum).

Four problem kinds cover shapes that a single method call can't express: linked lists with a cycle, an encode/decode round trip, a stateful `MinStack` class, and ordinary methods.

### 2.2 Python execution

Each submission runs in a fresh interpreter (`python -I`) with the names NeetCode pre-imports (`typing`, `collections`, `heapq`, `math`, `bisect`, and a `ListNode` class). Isolation means an infinite loop, crash or global state in one submission can't affect another, and a 10-second limit catches hangs.

### 2.3 C++ execution

For each C++ submission the harness generates a program: a prelude (standard headers, `ListNode`, list builders, and JSON-style result printers), the submission itself, and a `main()` with one block per test case. Python values are translated into C++ literals by type (for example `vector<vector<char>>` for Sudoku boards). Results are written to a separate file, so a submission's own `cout` debugging can't corrupt them. This was a real problem found during development: three submissions print debug output.

### 2.4 Index generation

`scripts/build_readme.py` runs the harness and writes the README: summary counts, then one table per roadmap topic with problem links, difficulty, a link to each submission, and its test status. A `--check` mode reports whether the README is current.

## 3. Features and Current Status

| Feature                                                    | Status  |
| ---------------------------------------------------------- | ------- |
| 79 submissions across 32 problems (10 Easy, 20 Medium, 2 Hard) | All pass |
| Python harness (isolated, time-limited)                     | Working |
| C++ harness (generated drivers, debug output ignored)       | Working |
| Harness self-tests (wrong answer, exception, compile error, timeout, debug output) | Working |
| README index by topic with live status                      | Working |
| Automatic README update after NeetCode syncs                | Working (CI) |
| New problems without test cases                             | Skipped and marked "no tests yet"; never fail CI |

## 4. Issues Identified and Resolutions

| #   | Issue                                                                                     | Resolution                                                                                      |
| --- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| 1   | No way to check that any submission works                                                 | Test harness with 123 cases; all 79 submissions verified                                        |
| 2   | README was the sync tool's generic text: no list of problems, links or progress           | Generated index by topic, with difficulty, links and status                                     |
| 3   | The README would go stale as new submissions arrived                                      | CI regenerates and commits it after each push to `main`                                         |
| 4   | Submissions rely on NeetCode's hidden prelude (no imports, no `ListNode` definition), so they can't run on their own | The harness supplies the same prelude for Python and C++                    |
| 5   | Some C++ submissions print debug output, which would break naive output parsing           | Results are written to a dedicated file                                                         |
| 6   | No licence                                                                                | MIT licence for the code; problem statements are NeetCode's and aren't included                |

No submission was incorrect, so no submission needed fixing. Submissions were deliberately left unchanged: they are a record of what was submitted, and editing them would misrepresent that record and conflict with the sync.

## 5. Industry Expectations and Improvements Implemented

| Expectation            | Implementation                                                                 |
| ---------------------- | ------------------------------------------------------------------------------ |
| Automated tests        | pytest suite: one test per submission plus 8 harness self-tests (87 in total)  |
| Test isolation         | One process per submission, time limits                                        |
| Continuous integration | GitHub Actions: ruff lint and format, pytest, README regeneration              |
| Code quality           | ruff (pycodestyle, pyflakes, isort, pyupgrade, bugbear) on all tooling code    |
| Reproducibility        | `pyproject.toml`, `requirements-dev.txt`, `.editorconfig`                       |
| Documentation          | Generated README, SETUP.md (including how to add test cases), this report      |
| Graceful growth        | Unknown problems are skipped with a clear message rather than failing          |

## 6. Testing and Evaluation

### 6.1 Validity of the harness

A harness that passes everything proves nothing, so the harness was tested against deliberately faulty submissions. It must report:

| Faulty submission                      | Expected report        | Result |
| -------------------------------------- | ---------------------- | ------ |
| Python returning a constant            | wrong answer           | ✅     |
| Python raising an exception            | exception message      | ✅     |
| C++ returning the input unchanged      | wrong answer           | ✅     |
| C++ with a syntax error                | "does not compile"     | ✅     |
| C++ with an infinite loop              | "timed out"            | ✅     |
| C++ correct but printing debug output  | pass                   | ✅     |

These cases are part of the permanent test suite (`tests/test_harness.py`).

### 6.2 Results

| Metric                         | Value                         |
| ------------------------------ | ----------------------------- |
| Problems with test cases       | 32 / 32                       |
| Test cases                     | 123                           |
| Submissions passing            | 79 / 79 (48 Python, 31 C++)   |
| pytest                         | 87 passed                     |
| Run time (8 cores, parallel)   | about 10 s                    |
| ruff                           | 0 findings                    |

### 6.3 Test-case design

Cases combine the examples from each problem statement with edge cases chosen to break common mistakes: empty inputs (`[]`, `""`), single elements, duplicates (3Sum with `[0,0,0,0]`), boundary positions in rotated arrays (`[2,1]`, `[5,1,3]`), large values (`10^9` bananas), truncation toward zero in Reverse Polish Notation, delimiter characters inside strings for encode/decode (`"a#b"`), and Sudoku boards that are invalid only by row, only by column, or only by 3×3 box.

## 7. Deployment

This is a code archive, not an application, so nothing is deployed. The README is the published artefact, and CI keeps it current on GitHub.

## 8. Limitations and Future Work

- Test cases are hand-written. Random differential testing against reference solutions would explore far more inputs.
- Running time isn't measured, so an O(n²) solution passes as long as it finishes within 10 seconds. Adding large inputs with tighter limits would flag inefficient solutions.
- Only Python and C++ are supported. NeetCode also syncs Java, JavaScript, Go and others.
- Big-O complexity and short notes per solution would make the index more useful for revision.

## References

1. NeetCode. *Roadmap and problems.* https://neetcode.io/roadmap
2. pytest. *Documentation.* https://docs.pytest.org
3. Astral. *Ruff linter and formatter.* https://docs.astral.sh/ruff/
4. GitHub. *Automatic token authentication in workflows* (why bot commits don't retrigger CI). https://docs.github.com/actions/security-guides/automatic-token-authentication
5. Python Software Foundation. *subprocess: timeouts and isolation.* https://docs.python.org/3/library/subprocess.html
