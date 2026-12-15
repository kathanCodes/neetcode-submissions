# Setup

How to run the test harness, add test cases for new problems, and regenerate the README.

## Requirements

| Tool    | Version                                       |
| ------- | --------------------------------------------- |
| Python  | 3.10 or newer (CI uses 3.12)                  |
| g++     | any version with C++17 (to test C++ solutions)|
| Git     | any recent version                            |

On Windows, use WSL or MSYS2 for `g++`. Without `g++`, the C++ tests fail with "g++ not installed" and the Python tests still run.

## Install

```bash
git clone https://github.com/kathanCodes/neetcode-submissions.git
cd neetcode-submissions
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Run the tests

```bash
pytest -n auto                      # all submissions in parallel + harness self-tests
pytest -k two-integer-sum           # one problem
python tests/harness.py             # readable PASS/FAIL list with failure details
python tests/harness.py --json      # machine-readable results
```

## Lint and format (tooling code only)

```bash
ruff check .
ruff format .
```

Submission files are deliberately excluded: they're kept exactly as submitted on NeetCode.

## Adding test cases for a new problem

When NeetCode syncs a problem that has no test cases, its tests are **skipped** and the README shows "➖ no tests yet". To add them, put an entry in `tests/problems.py`, keyed by the folder name:

```python
"two-integer-sum": {
    "title": "Two Sum", "difficulty": "Easy", "method": "twoSum",
    "cpp_args": ["vector<int>", "int"], "cpp_ret": "vector<int>",
    "cases": [([[3, 4, 5, 6], 7], [0, 1])],     # (arguments, expected result)
},
```

| Key                  | Meaning                                                                                 |
| -------------------- | --------------------------------------------------------------------------------------- |
| `method`             | Name of the `Solution` method                                                           |
| `cpp_args`, `cpp_ret`| C++ types: `int`, `bool`, `string`, `char`, `vector<...>`, `ListNode*`                    |
| `compare`            | `exact` (default), `unordered` (any order), `groups` (order of and within groups ignored) |
| `kind`               | `method` (default), `cycle` (linked list with a loop), `codec` (encode/decode round trip), `minstack` (class with operations) |

Then add the slug to the right topic in `TOPICS` in `scripts/build_readme.py`.

## Regenerate the README

```bash
python scripts/build_readme.py          # rewrite README.md
python scripts/build_readme.py --check  # fail if README.md is out of date
```

CI does this automatically after every push to `main`, including NeetCode syncs.

## How the harness works

- **Python:** each submission runs in a separate process with the same imports NeetCode provides (`typing`, `collections`, `heapq`, ...) and a 10-second limit.
- **C++:** each submission is combined with a generated `main()` that builds the inputs, calls the method and writes the results to a file. Debug output from the submission doesn't interfere. It's compiled with `g++ -std=c++17` and run with a 10-second limit.

## Troubleshooting

| Problem                                   | Fix                                                                           |
| ----------------------------------------- | ----------------------------------------------------------------------------- |
| C++ tests fail with "g++ not installed"   | Install a compiler (`sudo apt install g++`, Xcode tools on macOS, or WSL).    |
| `ModuleNotFoundError: harness`            | Run `pytest` from the repository root, so `pyproject.toml` is picked up.      |
| A new problem shows "no tests yet"        | Add its test cases (see above).                                               |
