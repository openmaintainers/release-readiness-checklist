#!/usr/bin/env python3
"""Validate release readiness against CHANGELOG.md and an optional checklist."""

import argparse
from pathlib import Path
import re
import sys


def check_changelog(changelog_path: Path, version: str) -> list[str]:
    errors: list[str] = []
    if not changelog_path.exists():
        return [f"Missing changelog file: {changelog_path}"]

    text = changelog_path.read_text(encoding="utf-8")
    clean_version = version.lstrip("v")
    pattern = rf"^##\s+\[{re.escape(clean_version)}\]"
    if not re.search(pattern, text, flags=re.MULTILINE):
        errors.append(
            f"CHANGELOG.md is missing a heading for '## [{clean_version}]'."
        )
    return errors


def check_checklist(checklist_path: Path) -> list[str]:
    errors: list[str] = []
    if not checklist_path.exists():
        return [f"Checklist file not found: {checklist_path}"]

    lines = checklist_path.read_text(encoding="utf-8").splitlines()
    unchecked = [
        (idx + 1, line.strip())
        for idx, line in enumerate(lines)
        if re.match(r"^\s*-\s*\[\s\]\s+", line)
    ]
    if unchecked:
        errors.append(f"Checklist has {len(unchecked)} unchecked item(s):")
        for line_no, text in unchecked[:10]:
            errors.append(f"  line {line_no}: {text}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate release readiness.")
    parser.add_argument("--version", required=True, help="Version to check, e.g. 1.2.0")
    parser.add_argument("--changelog", default="CHANGELOG.md", help="Path to CHANGELOG.md")
    parser.add_argument("--checklist", help="Optional path to completed checklist markdown")
    args = parser.parse_args()

    errors: list[str] = []
    errors.extend(check_changelog(Path(args.changelog), args.version))

    if args.checklist:
        errors.extend(check_checklist(Path(args.checklist)))

    if errors:
        print("Release readiness check FAILED:", file=sys.stderr)
        for err in errors:
            print(f"- {err}", file=sys.stderr)
        return 1

    print(f"Release readiness check PASSED for version '{args.version}'.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
