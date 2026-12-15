"""Test specifications for every NeetCode problem in this repository.

Each entry maps a problem folder name to:
  title, difficulty  -- shown in the README index
  method             -- the Solution method to call
  cpp_args, cpp_ret  -- C++ parameter and return types, used to build a test driver
  cases              -- list of (args, expected)
  compare            -- how results are compared (see harness.normalise)
  kind               -- "method" (default), "cycle", "codec" or "minstack"

Expected values follow NeetCode's problem statements (https://neetcode.io/practice).
"""

EMPTY_SUDOKU = [["."] * 9 for _ in range(9)]


def sudoku(*cells):
    """A 9x9 board with the given (row, col, digit) cells filled in."""
    board = [row[:] for row in EMPTY_SUDOKU]
    for r, c, d in cells:
        board[r][c] = d
    return board


CLASSIC_SUDOKU = [
    list("53..7...."),
    list("6..195..."),
    list(".98....6."),
    list("8...6...3"),
    list("4..8.3..1"),
    list("7...2...6"),
    list(".6....28."),
    list("...419..5"),
    list("....8..79"),
]

PROBLEMS = {
    "anagram-groups": {
        "title": "Group Anagrams",
        "difficulty": "Medium",
        "method": "groupAnagrams",
        "cpp_args": ["vector<string>"],
        "cpp_ret": "vector<vector<string>>",
        "compare": "groups",
        "cases": [
            ([["act", "pots", "tops", "cat", "stop", "hat"]], [["hat"], ["act", "cat"], ["stop", "pots", "tops"]]),
            ([["x"]], [["x"]]),
            ([[""]], [[""]]),
        ],
    },
    "binary-search": {
        "title": "Binary Search",
        "difficulty": "Easy",
        "method": "search",
        "cpp_args": ["vector<int>", "int"],
        "cpp_ret": "int",
        "cases": [
            ([[-1, 0, 2, 4, 6, 8], 4], 3),
            ([[-1, 0, 2, 4, 6, 8], 3], -1),
            ([[5], 5], 0),
            ([[5], -5], -1),
            ([[1, 2], 2], 1),
        ],
    },
    "buy-and-sell-crypto": {
        "title": "Best Time to Buy and Sell Stock",
        "difficulty": "Easy",
        "method": "maxProfit",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "int",
        "cases": [([[10, 1, 5, 6, 7, 1]], 6), ([[10, 8, 7, 5, 2]], 0), ([[1]], 0), ([[2, 4, 1, 7]], 6)],
    },
    "car-fleet": {
        "title": "Car Fleet",
        "difficulty": "Medium",
        "method": "carFleet",
        "cpp_args": ["int", "vector<int>", "vector<int>"],
        "cpp_ret": "int",
        "cases": [
            ([10, [1, 4], [3, 2]], 1),
            ([10, [4, 1, 0, 7], [2, 2, 1, 1]], 3),
            ([12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]], 3),
            ([10, [3], [3]], 1),
        ],
    },
    "daily-temperatures": {
        "title": "Daily Temperatures",
        "difficulty": "Medium",
        "method": "dailyTemperatures",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "vector<int>",
        "cases": [([[30, 38, 30, 36, 35, 40, 28]], [1, 4, 1, 2, 1, 0, 0]), ([[22, 21, 20]], [0, 0, 0])],
    },
    "duplicate-integer": {
        "title": "Contains Duplicate",
        "difficulty": "Easy",
        "method": "hasDuplicate",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "bool",
        "cases": [([[1, 2, 3, 3]], True), ([[1, 2, 3, 4]], False), ([[]], False), ([[7, 7]], True)],
    },
    "eating-bananas": {
        "title": "Koko Eating Bananas",
        "difficulty": "Medium",
        "method": "minEatingSpeed",
        "cpp_args": ["vector<int>", "int"],
        "cpp_ret": "int",
        "cases": [
            ([[1, 4, 3, 2], 9], 2),
            ([[25, 10, 23, 4], 4], 25),
            ([[3, 6, 7, 11], 8], 4),
            ([[30, 11, 23, 4, 20], 5], 30),
            ([[1000000000], 2], 500000000),
        ],
    },
    "evaluate-reverse-polish-notation": {
        "title": "Evaluate Reverse Polish Notation",
        "difficulty": "Medium",
        "method": "evalRPN",
        "cpp_args": ["vector<string>"],
        "cpp_ret": "int",
        "cases": [
            ([["1", "2", "+", "3", "*", "4", "-"]], 5),
            ([["4", "13", "5", "/", "+"]], 6),
            ([["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]], 22),
        ],
    },
    "find-minimum-in-rotated-sorted-array": {
        "title": "Find Minimum in Rotated Sorted Array",
        "difficulty": "Medium",
        "method": "findMin",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "int",
        "cases": [
            ([[3, 4, 5, 6, 1, 2]], 1),
            ([[4, 5, 0, 1, 2, 3]], 0),
            ([[4, 5, 6, 7]], 4),
            ([[1]], 1),
            ([[2, 1]], 1),
        ],
    },
    "find-target-in-rotated-sorted-array": {
        "title": "Search in Rotated Sorted Array",
        "difficulty": "Medium",
        "method": "search",
        "cpp_args": ["vector<int>", "int"],
        "cpp_ret": "int",
        "cases": [
            ([[3, 4, 5, 6, 1, 2], 1], 4),
            ([[3, 5, 6, 0, 1, 2], 4], -1),
            ([[1], 1], 0),
            ([[1, 3], 3], 1),
            ([[5, 1, 3], 5], 0),
        ],
    },
    "is-anagram": {
        "title": "Valid Anagram",
        "difficulty": "Easy",
        "method": "isAnagram",
        "cpp_args": ["string", "string"],
        "cpp_ret": "bool",
        "cases": [(["racecar", "carrace"], True), (["jar", "jam"], False), (["a", "ab"], False)],
    },
    "is-palindrome": {
        "title": "Valid Palindrome",
        "difficulty": "Easy",
        "method": "isPalindrome",
        "cpp_args": ["string"],
        "cpp_ret": "bool",
        "cases": [(["Was it a car or a cat I saw?"], True), (["tab a cat"], False), ([" "], True), (["0P"], False)],
    },
    "largest-rectangle-in-histogram": {
        "title": "Largest Rectangle in Histogram",
        "difficulty": "Hard",
        "method": "largestRectangleArea",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "int",
        "cases": [([[7, 1, 7, 2, 2, 4]], 8), ([[1, 3, 7]], 7), ([[2, 1, 5, 6, 2, 3]], 10), ([[2, 4]], 4)],
    },
    "linked-list-cycle-detection": {
        "title": "Linked List Cycle Detection",
        "difficulty": "Easy",
        "method": "hasCycle",
        "kind": "cycle",
        "cpp_args": ["ListNode*"],
        "cpp_ret": "bool",
        # args: (values, index the tail links back to, or -1)
        "cases": [([[1, 2, 3, 4], 1], True), ([[1, 2], -1], False), ([[1], 0], True), ([[], -1], False)],
    },
    "longest-consecutive-sequence": {
        "title": "Longest Consecutive Sequence",
        "difficulty": "Medium",
        "method": "longestConsecutive",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "int",
        "cases": [([[2, 20, 4, 10, 3, 4, 5]], 4), ([[0, 3, 2, 5, 4, 6, 1, 1]], 7), ([[]], 0)],
    },
    "longest-repeating-substring-with-replacement": {
        "title": "Longest Repeating Character Replacement",
        "difficulty": "Medium",
        "method": "characterReplacement",
        "cpp_args": ["string", "int"],
        "cpp_ret": "int",
        "cases": [(["XYYX", 2], 4), (["AAABABB", 1], 5), (["ABAB", 0], 1)],
    },
    "longest-substring-without-duplicates": {
        "title": "Longest Substring Without Repeating Characters",
        "difficulty": "Medium",
        "method": "lengthOfLongestSubstring",
        "cpp_args": ["string"],
        "cpp_ret": "int",
        "cases": [(["zxyzxyz"], 3), (["xxxx"], 1), ([""], 0), (["pwwkew"], 3), (["abba"], 2)],
    },
    "max-water-container": {
        "title": "Container With Most Water",
        "difficulty": "Medium",
        "method": "maxArea",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "int",
        "cases": [([[1, 7, 2, 5, 4, 7, 3, 6]], 36), ([[2, 2, 2]], 4)],
    },
    "merge-two-sorted-linked-lists": {
        "title": "Merge Two Sorted Linked Lists",
        "difficulty": "Easy",
        "method": "mergeTwoLists",
        "cpp_args": ["ListNode*", "ListNode*"],
        "cpp_ret": "ListNode*",
        "cases": [([[1, 2, 4], [1, 3, 5]], [1, 1, 2, 3, 4, 5]), ([[], [1, 2]], [1, 2]), ([[], []], [])],
    },
    "minimum-stack": {
        "title": "Minimum Stack",
        "difficulty": "Medium",
        "kind": "minstack",
        # args: list of operations; expected: the value of every operation that returns one
        "cases": [
            ([[["push", 1], ["push", 2], ["push", 0], ["getMin"], ["pop"], ["top"], ["getMin"]]], [0, 2, 1]),
            ([[["push", 0], ["push", 1], ["push", 0], ["getMin"], ["pop"], ["getMin"]]], [0, 0]),
        ],
    },
    "permutation-string": {
        "title": "Permutation in String",
        "difficulty": "Medium",
        "method": "checkInclusion",
        "cpp_args": ["string", "string"],
        "cpp_ret": "bool",
        "cases": [(["abc", "lecabee"], True), (["abc", "lecaabee"], False), (["ab", "a"], False)],
    },
    "products-of-array-discluding-self": {
        "title": "Product of Array Except Self",
        "difficulty": "Medium",
        "method": "productExceptSelf",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "vector<int>",
        "cases": [
            ([[1, 2, 4, 6]], [48, 24, 12, 8]),
            ([[-1, 0, 1, 2, 3]], [0, -6, 0, 0, 0]),
            ([[0, 0]], [0, 0]),
            ([[0, 4, 0]], [0, 0, 0]),
        ],
    },
    "reverse-a-linked-list": {
        "title": "Reverse Linked List",
        "difficulty": "Easy",
        "method": "reverseList",
        "cpp_args": ["ListNode*"],
        "cpp_ret": "ListNode*",
        "cases": [([[0, 1, 2, 3]], [3, 2, 1, 0]), ([[]], []), ([[5]], [5])],
    },
    "search-2d-matrix": {
        "title": "Search a 2D Matrix",
        "difficulty": "Medium",
        "method": "searchMatrix",
        "cpp_args": ["vector<vector<int>>", "int"],
        "cpp_ret": "bool",
        "cases": [
            ([[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 10], True),
            ([[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 15], False),
            ([[[1]], 2], False),
            ([[[1, 3]], 3], True),
            ([[[1], [3]], 3], True),
        ],
    },
    "string-encode-and-decode": {
        "title": "Encode and Decode Strings",
        "difficulty": "Medium",
        "kind": "codec",
        "cpp_args": ["vector<string>"],
        # args: list of strings; expected: decode(encode(x)) == x
        "cases": [
            ([["neet", "code", "love", "you"]], ["neet", "code", "love", "you"]),
            ([["we", "say", ":", "yes"]], ["we", "say", ":", "yes"]),
            ([[""]], [""]),
            ([[]], []),
            ([["a#b", "5#x", "12"]], ["a#b", "5#x", "12"]),
        ],
    },
    "three-integer-sum": {
        "title": "3Sum",
        "difficulty": "Medium",
        "method": "threeSum",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "vector<vector<int>>",
        "compare": "groups",
        "cases": [
            ([[-1, 0, 1, 2, -1, -4]], [[-1, -1, 2], [-1, 0, 1]]),
            ([[0, 1, 1]], []),
            ([[0, 0, 0]], [[0, 0, 0]]),
            ([[0, 0, 0, 0]], [[0, 0, 0]]),
        ],
    },
    "top-k-elements-in-list": {
        "title": "Top K Frequent Elements",
        "difficulty": "Medium",
        "method": "topKFrequent",
        "cpp_args": ["vector<int>", "int"],
        "cpp_ret": "vector<int>",
        "compare": "unordered",
        "cases": [
            ([[1, 2, 2, 3, 3, 3], 2], [2, 3]),
            ([[7, 7], 1], [7]),
            ([[1], 1], [1]),
            ([[4, 1, -1, 2, -1, 2, 3], 2], [-1, 2]),
        ],
    },
    "trapping-rain-water": {
        "title": "Trapping Rain Water",
        "difficulty": "Hard",
        "method": "trap",
        "cpp_args": ["vector<int>"],
        "cpp_ret": "int",
        "cases": [([[0, 2, 0, 3, 1, 0, 1, 3, 2, 1]], 9), ([[4, 2, 0, 3, 2, 5]], 9), ([[1]], 0), ([[3, 0, 3]], 3)],
    },
    "two-integer-sum": {
        "title": "Two Sum",
        "difficulty": "Easy",
        "method": "twoSum",
        "cpp_args": ["vector<int>", "int"],
        "cpp_ret": "vector<int>",
        "cases": [([[3, 4, 5, 6], 7], [0, 1]), ([[4, 5, 6], 10], [0, 2]), ([[5, 5], 10], [0, 1])],
    },
    "two-integer-sum-ii": {
        "title": "Two Sum II (Input Array Is Sorted)",
        "difficulty": "Medium",
        "method": "twoSum",
        "cpp_args": ["vector<int>", "int"],
        "cpp_ret": "vector<int>",
        "cases": [([[1, 2, 3, 4], 3], [1, 2]), ([[2, 7, 11, 15], 9], [1, 2]), ([[-1, 0], -1], [1, 2])],
    },
    "validate-parentheses": {
        "title": "Valid Parentheses",
        "difficulty": "Easy",
        "method": "isValid",
        "cpp_args": ["string"],
        "cpp_ret": "bool",
        "cases": [(["[]"], True), (["([{}])"], True), (["[(])"], False), (["("], False), (["]"], False)],
    },
    "valid-sudoku": {
        "title": "Valid Sudoku",
        "difficulty": "Medium",
        "method": "isValidSudoku",
        "cpp_args": ["vector<vector<char>>"],
        "cpp_ret": "bool",
        "cases": [
            ([CLASSIC_SUDOKU], True),
            ([sudoku((0, 0, "1"), (0, 8, "1"))], False),  # same row
            ([sudoku((0, 0, "1"), (8, 0, "1"))], False),  # same column
            ([sudoku((0, 0, "1"), (1, 1, "1"))], False),  # same 3x3 box only
            ([sudoku((4, 4, "9"), (3, 5, "9"))], False),  # same centre box only
            ([sudoku((0, 0, "1"), (1, 3, "1"), (2, 6, "1"))], True),
            ([EMPTY_SUDOKU], True),
        ],
    },
}
