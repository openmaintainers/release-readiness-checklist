#!/usr/bin/env python3
"""Generate a populated pre-release checklist from the repository templates."""

import argparse
import datetime
from pathlib import Path
import sys

TEMPLATE_MAP = {
    "standard": "release-checklist.md",
    "major": "major-release-checklist.md",
    "security": "security-patch-checklist.md",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a release readiness checklist.")
    parser.add_argument("--version", required=True, help="Release tag/version, e.g. v1.3.0")
    parser.add_argument(
        "--type",
        choices=TEMPLATE_MAP.keys(),
        default="standard",
        help="Checklist type (default: standard)",
    )
    parser.add_argument(
        "--date",
        default=datetime.date.today().isoformat(),
        help="Target release date in YYYY-MM-DD (default: today)",
    )
    parser.add_argument(
        "--output",
        help="Output markdown file path (prints to stdout if omitted)",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    template_path = repo_root / "templates" / TEMPLATE_MAP[args.type]
    if not template_path.exists():
        print(f"Error: template not found at {template_path}", file=sys.stderr)
        return 1

    version = args.version if args.version.startswith("v") else f"v{args.version}"
    version_num = version.lstrip("v")

    content = template_path.read_text(encoding="utf-8")
    content = (
        content.replace("{{VERSION}}", version)
        .replace("{{VERSION_NUM}}", version_num)
        .replace("{{DATE}}", args.date)
    )

    if args.output:
        out_path = Path(args.output)
        out_path.write_text(content, encoding="utf-8")
        print(f"Generated {out_path}")
    else:
        print(content)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
