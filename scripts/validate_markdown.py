#!/usr/bin/env python3
"""Validate local Markdown links and fenced diagram/code blocks.

Run from any directory: python scripts/validate_markdown.py
This intentionally uses only the Python standard library.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!??\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))(?:\s+['\"][^)]*['\"])?\)")
FENCE_RE = re.compile(r"^\s*```")
MERMAID_RE = re.compile(r"^\s*```mermaid\s*$", re.IGNORECASE)
BAD_MERMAID_RE = re.compile(r"^\s*flowchart\s+(?:TD|TB|BT|LR|RL)\\\s+")

errors: list[str] = []
markdown_files = sorted(ROOT.rglob("*.md"))

for file_path in markdown_files:
    relative = file_path.relative_to(ROOT)
    lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()

    # Fenced blocks must be balanced.
    fence_lines = [i for i, line in enumerate(lines, 1) if FENCE_RE.match(line)]
    if len(fence_lines) % 2:
        errors.append(f"{relative}: unclosed fenced code block (line {fence_lines[-1]})")

    # Detect a known malformed Mermaid declaration caused by an escaped newline.
    for line_no, line in enumerate(lines, 1):
        if BAD_MERMAID_RE.search(line):
            errors.append(f"{relative}:{line_no}: malformed Mermaid flowchart declaration")

    # Resolve local Markdown links. External URLs and pure anchors are skipped.
    for line_no, line in enumerate(lines, 1):
        for match in LINK_RE.finditer(line):
            raw_target = match.group(1) or match.group(2) or ""
            target = raw_target.strip()
            if not target or target.startswith("#"):
                continue
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            local_part = unquote(parsed.path)
            if not local_part:
                continue
            candidate = (file_path.parent / local_part).resolve()
            try:
                candidate.relative_to(ROOT)
            except ValueError:
                errors.append(f"{relative}:{line_no}: link escapes repository: {target}")
                continue
            if candidate.is_dir():
                exists = (candidate / "README.md").is_file() or (candidate / "index.md").is_file()
            else:
                exists = candidate.is_file()
            if not exists:
                errors.append(f"{relative}:{line_no}: broken local link: {target}")

if errors:
    print("Documentation validation failed:")
    for error in errors:
        print(f" - {error}")
    print(f"\nChecked {len(markdown_files)} Markdown files; found {len(errors)} issue(s).")
    sys.exit(1)

print(f"Documentation validation passed: {len(markdown_files)} Markdown files checked.")
