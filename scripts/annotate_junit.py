#!/usr/bin/env python3
"""Emit one GitHub Actions ::error annotation per failing junit test case.

Usage:
    python3 scripts/annotate_junit.py reports
    python3 scripts/annotate_junit.py reports/pytest-tests.xml reports/pytest-smoke.xml

Each argument may be a junit XML file or a directory (every *.xml in it is read).
Output is one line per failing <testcase>:

    ::error file=<path>,line=<line>::FAILED <test> - <message>

Nothing is printed when there are no failures, so a green run gains no
annotations. The script never fails the build: an unreadable or malformed file
is reported as a ::warning and skipped, and the exit status is always 0.
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

MAX_MESSAGE = 1000
FAIL_TAGS = ("failure", "error")


def _escape_data(text: str) -> str:
    """Escape the message part of a workflow command (everything after ::)."""
    return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def _escape_prop(text: str) -> str:
    """Escape a property value (the file=...,line=... part)."""
    return _escape_data(text).replace(":", "%3A").replace(",", "%2C")


def _collapse(text: str) -> str:
    """One line, keeping the tail when it is too long.

    The first line says which test failed; the last line of a traceback carries
    the assertion message, which is the value the run actually read. Both are
    kept when the message has to be shortened.
    """
    flat = " ".join(text.split())
    if len(flat) <= MAX_MESSAGE:
        return flat
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    tail = lines[-1] if lines else ""
    if not tail or tail in flat[: MAX_MESSAGE // 2]:
        return flat[:MAX_MESSAGE]
    room = MAX_MESSAGE - len(tail) - 5
    if room < MAX_MESSAGE // 2:
        # The "last line" is not a short assertion but most of the message, so
        # keeping it would blow the cap. Hard truncate instead.
        return flat[:MAX_MESSAGE]
    return f"{flat[:room]} ... {tail}"


def _candidates(classname: str) -> list[str]:
    """Turn a junit classname into plausible source paths, most specific first.

    pytest writes classname="tests.test_all"; a class-scoped case writes
    classname="tests.test_x.TestThing". The module path is the longest prefix
    that names an existing file, so classes drop off the end.
    """
    parts = [p for p in classname.split(".") if p]
    out = []
    while parts:
        out.append("/".join(parts) + ".py")
        parts.pop()
    return out


def _location(case: ET.Element) -> tuple[str, str]:
    line = case.get("line") or "1"
    path = case.get("file")
    if path:
        return path, line
    classname = case.get("classname") or ""
    for candidate in _candidates(classname):
        if Path(candidate).exists():
            return candidate, line
    candidates = _candidates(classname)
    return (candidates[0] if candidates else "unknown"), line


def _failure(case: ET.Element) -> str | None:
    for tag in FAIL_TAGS:
        node = case.find(tag)
        if node is None:
            continue
        message = node.get("message") or ""
        if not message.strip():
            message = node.text or tag
        return _collapse(message)
    return None


def _xml_files(targets: list[str]) -> list[Path]:
    files: list[Path] = []
    for target in targets:
        path = Path(target)
        if path.is_dir():
            files.extend(sorted(path.glob("*.xml")))
        elif path.is_file():
            files.append(path)
        else:
            print(f"::warning::annotate_junit: no such file or directory: {target}")
    return files


def main(argv: list[str]) -> int:
    targets = argv[1:] or ["reports"]
    for xml_path in _xml_files(targets):
        try:
            root = ET.parse(xml_path).getroot()
        except (ET.ParseError, OSError) as exc:
            print(f"::warning::annotate_junit: cannot read {xml_path}: {exc}")
            continue
        for case in root.iter("testcase"):
            message = _failure(case)
            if message is None:
                continue
            path, line = _location(case)
            name = case.get("name") or "<unnamed>"
            print(
                f"::error file={_escape_prop(path)},line={_escape_prop(line)}::"
                f"FAILED {name} - {_escape_data(message)}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
