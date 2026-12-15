"""The harness itself must catch wrong answers, crashes and hangs in both languages."""

import harness

WRONG_PY = """
class Solution:
    def search(self, nums, target):
        return -1
"""

CRASH_PY = """
class Solution:
    def search(self, nums, target):
        raise ValueError("boom")
"""

CORRECT_PY = """
class Solution:
    def search(self, nums, target):
        return nums.index(target) if target in nums else -1
"""

NOISY_CPP = """
class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        cout << "debug output" << endl;  // must not confuse the harness
        ListNode* prev = nullptr;
        while (head) { ListNode* next = head->next; head->next = prev; prev = head; head = next; }
        return prev;
    }
};
"""

WRONG_CPP = """
class Solution { public: ListNode* reverseList(ListNode* head) { return head; } };
"""

BROKEN_CPP = """
class Solution { public: ListNode* reverseList(ListNode* head) { return head } };
"""

HANGING_CPP = """
class Solution { public: ListNode* reverseList(ListNode* head) { while (true) {} } };
"""


def write(tmp_path, problem, name, code):
    folder = tmp_path / problem
    folder.mkdir(exist_ok=True)
    path = folder / name
    path.write_text(code)
    return path


def test_correct_python_passes(tmp_path):
    assert harness.run(write(tmp_path, "binary-search", "submission-0.py", CORRECT_PY)).ok


def test_wrong_python_fails(tmp_path):
    result = harness.run(write(tmp_path, "binary-search", "submission-0.py", WRONG_PY))
    assert not result.ok and "expected 3, got -1" in result.failures[0]


def test_python_exception_is_reported(tmp_path):
    result = harness.run(write(tmp_path, "binary-search", "submission-0.py", CRASH_PY))
    assert not result.ok and "ValueError: boom" in result.failures[0]


def test_cpp_debug_output_is_ignored(tmp_path):
    assert harness.run(write(tmp_path, "reverse-a-linked-list", "submission-0.cpp", NOISY_CPP)).ok


def test_wrong_cpp_fails(tmp_path):
    assert not harness.run(write(tmp_path, "reverse-a-linked-list", "submission-0.cpp", WRONG_CPP)).ok


def test_cpp_compile_error_is_reported(tmp_path):
    result = harness.run(write(tmp_path, "reverse-a-linked-list", "submission-0.cpp", BROKEN_CPP))
    assert "does not compile" in result.failures[0]


def test_cpp_timeout_is_reported(tmp_path, monkeypatch):
    monkeypatch.setattr(harness, "TIMEOUT", 2)
    result = harness.run(write(tmp_path, "reverse-a-linked-list", "submission-0.cpp", HANGING_CPP))
    assert "timed out" in result.failures[0]


def test_unordered_and_group_comparison():
    assert harness.normalise([3, 1, 2], "unordered") == [1, 2, 3]
    assert harness.normalise([["b", "a"], ["c"]], "groups") == harness.normalise([["c"], ["a", "b"]], "groups")
