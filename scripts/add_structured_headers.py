#!/usr/bin/env python3
"""Append concise structured Primitive/Technique/Target/Verifier/Control headers
to challenges/c0800..c1399 docstrings derived strictly from each file's own
title, docstring, filename, KIND, and SCALE.
"""

from __future__ import annotations

import ast
import glob
import pathlib
import re

HEADER_RE = re.compile(r"^\s*(Primitive|Technique|Target|Verifier|Control)\s*:", re.MULTILINE)


def _extract_title_and_control(doc: str, stem: str) -> tuple[str, str]:
    lines = [ln.strip() for ln in doc.splitlines() if ln.strip() and not set(ln.strip()) <= {"="}]
    title = lines[0] if lines else stem
    ctrl = "see negative-control assertion in main()"
    for ln in lines:
        if ln.lower().startswith("control:"):
            ctrl = ln.split(":", 1)[1].strip()
            break
    return title, ctrl


def main() -> int:
    changed = 0
    for p in sorted(glob.glob("challenges/c*.py")):
        m = re.search(r"/c(\d+)_(.+)\.py$", p)
        if not m:
            continue
        idx = int(m.group(1))
        if not (800 <= idx <= 1399):
            continue
        path = pathlib.Path(p)
        src = path.read_text(encoding="utf-8")
        if len(HEADER_RE.findall(src)) >= 3:
            continue

        try:
            tree = ast.parse(src, filename=p)
        except SyntaxError:
            continue
        doc = ast.get_docstring(tree, clean=False)
        if not doc or not tree.body or not isinstance(tree.body[0], ast.Expr):
            continue
        doc_node = tree.body[0]
        if not (isinstance(doc_node.value, ast.Constant) and isinstance(doc_node.value.value, str)):
            continue

        # Locate the closing triple quotes of the module docstring
        dm = re.search(r'("""|\'\'\')([\s\S]*?)(\1)', src)
        if not dm:
            continue

        title, ctrl = _extract_title_and_control(doc, m.group(2))
        kind_m = re.search(r'^\s*KIND\s*=\s*"([^"]+)"', src, re.MULTILINE)
        scale_m = re.search(r'^\s*SCALE\s*=\s*"([^"]+)"', src, re.MULTILINE)
        kind = kind_m.group(1) if kind_m else "unknown"
        scale = scale_m.group(1) if scale_m else "unspecified"
        slug = m.group(2).replace("_", " ")

        block = (
            f"\n\nPrimitive : {slug}\n"
            f"Technique : {title}\n"
            f"Target    : kind={kind}, scale={scale} (local self-contained harness)\n"
            f"Verifier  : main() assertions in {path.name}\n"
            f"Control   : {ctrl}\n"
        )
        end = dm.end(2)
        new_src = src[:end].rstrip() + block + src[end:]
        path.write_text(new_src, encoding="utf-8")
        changed += 1

    print(f"updated={changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
