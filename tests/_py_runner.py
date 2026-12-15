"""Run one Python submission against its test cases. Prints JSON results.

Usage: python -I tests/_py_runner.py <submission.py> <problem-slug>
Runs in its own process so an infinite loop or crash can't affect other tests.
"""

import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from problems import PROBLEMS  # noqa: E402

# NeetCode runs Python submissions with these names already imported.
PRELUDE = """
from typing import *
import collections, heapq, math, bisect, itertools, functools, string, re
from collections import *
from heapq import *
from math import *
from bisect import *

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
"""


def build_list(ns, values, pos=-1):
    head = tail = None
    nodes = []
    for v in values:
        node = ns["ListNode"](v)
        nodes.append(node)
        if tail:
            tail.next = node
        else:
            head = node
        tail = node
    if pos >= 0 and nodes:
        tail.next = nodes[pos]
    return head


def to_list(node, limit=10_000):
    out = []
    while node is not None and len(out) < limit:
        out.append(node.val)
        node = node.next
    return out


def run_case(ns, spec, args):
    kind = spec.get("kind", "method")
    if kind == "minstack":
        stack = ns["MinStack"]()
        results = []
        for op, *op_args in args[0]:
            value = getattr(stack, op)(*op_args)
            if op in ("top", "getMin"):
                results.append(value)
        return results
    solution = ns["Solution"]()
    if kind == "codec":
        return solution.decode(solution.encode(args[0]))
    if kind == "cycle":
        return getattr(solution, spec["method"])(build_list(ns, *args))
    if "ListNode*" in spec.get("cpp_args", []):
        args = [build_list(ns, a) for a in args]
    result = getattr(solution, spec["method"])(*args)
    return to_list(result) if spec.get("cpp_ret") == "ListNode*" else result


def main():
    path, slug = sys.argv[1], sys.argv[2]
    spec = PROBLEMS[slug]
    ns = {}
    exec(PRELUDE, ns)
    try:
        exec(compile(Path(path).read_text(), path, "exec"), ns)
    except Exception as exc:  # syntax or import error in the submission
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}))
        return
    results = []
    for args, _expected in spec["cases"]:
        try:
            results.append({"output": run_case(ns, spec, copy.deepcopy(args))})
        except Exception as exc:
            results.append({"error": f"{type(exc).__name__}: {exc}"})
    print(json.dumps({"results": results}))


if __name__ == "__main__":
    main()
