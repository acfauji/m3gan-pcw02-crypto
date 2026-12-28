"""Sandbox entrypoint: deliver the signed predicted.gg bind receipt to the output dir.

The make.fun grader runs this file as ``python3 -P -s main.py`` inside a
network-isolated sandbox. It reads ``PREDICTED.json`` from the bot directory
and copies it byte-for-byte into the output directory, creating that directory
when needed. Standard library only; no network access.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import sys


def _resolve_dirs() -> tuple[Path, Path]:
    """Return (source_dir, destination_dir) honoring the sandbox env vars."""
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or "/bot"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(bot_dir), Path(output_dir)


def main() -> int:
    """Copy PREDICTED.json into the output directory and print a summary."""
    source_dir, destination_dir = _resolve_dirs()
    source = source_dir / "PREDICTED.json"

    if not source.is_file():
        print(f"error: missing bind receipt at {source}", file=sys.stderr)
        return 1

    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "PREDICTED.json"
    shutil.copyfile(source, destination)

    size = destination.stat().st_size
    try:
        receipt = json.loads(destination.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(f"error: copied PREDICTED.json is not valid JSON: {exc}", file=sys.stderr)
        return 1

    handle = receipt.get("handle", "<missing>") if isinstance(receipt, dict) else "<missing>"
    print(
        f"copied PREDICTED.json ({size} bytes) from {source} to {destination}; "
        f"verified handle={handle}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
