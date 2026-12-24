#!/usr/bin/env python3
"""Static AST gate rejecting vacuous tautologies in challenges/c*.py.

Catches:
1. Constant `assert True` or `assert not False`.
2. `var = not (cond)` where `cond` is asserted truthy in the same file.
3. Exact `(forged_* != expected_*)` / `(forged_* == expected_*)` tautology pairs
   with no intervening verifier call.
"""

from __future__ import annotations

import ast
import glob
import sys


def _dump(node: ast.AST | None) -> str:
    return ast.dump(node) if node is not None else ""


def scan_file(path: str) -> list[str]:
    issues: list[str] = []
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    try:
        tree = ast.parse(src, filename=path)
    except SyntaxError as exc:
        issues.append(f"{path}:{exc.lineno}: syntax error: {exc.msg}")
        return issues

    assert_tests: set[str] = set()
    assigned_neg: list[tuple[int, str, str]] = []
    eq_pairs: dict[tuple[str, str], tuple[int, str]] = {}
    neq_pairs: list[tuple[tuple[str, str], int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            if isinstance(node.test, ast.Constant) and bool(node.test.value) is True:
                issues.append(f"{path}:{node.lineno}: constant assert True")
            if isinstance(node.test, ast.UnaryOp) and isinstance(node.test.op, ast.Not):
                if isinstance(node.test.operand, ast.Constant) and bool(node.test.operand.value) is False:
                    issues.append(f"{path}:{node.lineno}: constant assert not False")
            assert_tests.add(_dump(node.test))
        elif isinstance(node, ast.Assign):
            if isinstance(node.value, ast.UnaryOp) and isinstance(node.value.op, ast.Not):
                assigned_neg.append((node.lineno, _dump(node.value.operand), ast.unparse(node)))
        elif isinstance(node, ast.Compare) and len(node.ops) == 1 and len(node.comparators) == 1:
            left_s = ast.unparse(node.left)
            key = (_dump(node.left), _dump(node.comparators[0]))
            if isinstance(node.ops[0], ast.Eq):
                eq_pairs[key] = (node.lineno, ast.unparse(node))
            elif isinstance(node.ops[0], ast.NotEq) and left_s.startswith("forged_"):
                neq_pairs.append((key, node.lineno, ast.unparse(node)))

    for lineno, operand_dump, code in assigned_neg:
        if operand_dump in assert_tests:
            issues.append(f"{path}:{lineno}: negation of asserted condition: {code}")

    for key, ln, txt in neq_pairs:
        if key in eq_pairs:
            ln2, txt2 = eq_pairs[key]
            issues.append(f"{path}:{ln}: vacuous pair `{txt}` <--> :{ln2} `{txt2}`")

    return issues


def main() -> int:
    files = sorted(glob.glob("challenges/c*.py"))
    all_issues: list[str] = []
    for path in files:
        all_issues.extend(scan_file(path))
    if all_issues:
        for item in all_issues:
            print(item, file=sys.stderr)
        print(f"FAIL: {len(all_issues)} vacuous tautology issue(s) across {len(files)} files", file=sys.stderr)
        return 1
    print(f"PASS: 0 vacuous tautologies across {len(files)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
