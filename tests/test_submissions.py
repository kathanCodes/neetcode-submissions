"""Every submission must pass the test cases for its problem.

New problems synced from NeetCode are skipped (not failed) until test cases are
added to tests/problems.py, so a sync never turns CI red on its own.
"""

import pytest
from harness import PROBLEMS, run, submissions

ALL = submissions()


@pytest.mark.parametrize("path", ALL, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_submission(path):
    if path.parent.name not in PROBLEMS:
        pytest.skip(f"no test cases yet for {path.parent.name}: add them to tests/problems.py")
    result = run(path)
    assert result.ok, "\n".join(result.failures)
