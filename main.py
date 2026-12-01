#!/usr/bin/env python3
"""One Word Monday gate: exports entry.txt if it passes the 1..MAX check."""
import json
import os
import sys
from pathlib import Path

SPAN_MAX = 200


def nonblank(blob):
    candidates = list(filter(lambda r: r.strip(), blob.replace("\r", "").split("\n")))
    return candidates[0].strip() if candidates else None


def main():
    root = Path(__file__).resolve().parent
    try:
        blob = (root / "entry.txt").read_text(encoding="utf-8")
    except OSError as why:
        print(json.dumps({"state": "read-error", "why": str(why)}))
        return 1
    line = nonblank(blob)
    if line is None:
        print(json.dumps({"state": "blank"}))
        return 1
    if len(line) > SPAN_MAX:
        print(json.dumps({"state": "reject", "chars": len(line)}))
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8", newline="\n")
    print(json.dumps({"state": "accept", "chars": len(line)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
