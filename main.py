#!/usr/bin/env python3
"""Write the entry sentence to the output directory.

Reads entry.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The output file is written
directly with open() and chmodded 0644 before exit, so the grader — which
reads the output as a different user — can read it. Never use tempfile for
outputs: a temp file's mode 0600 survives a rename and fails the grade run.
"""

import hashlib
import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    line = text.strip()
    # Gate: one sentence, 1-120 chars (tightest known one-liner gate).
    if not line or len(line) > 120:
        print(f"entry failed gate: {len(line)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(out, 0o644)
    # Read-back verify: mode + content + md5, as the grader will see it.
    mode = os.stat(out).st_mode & 0o777
    with open(out, "r", encoding="utf-8") as f:
        back = f.read()
    digest = hashlib.md5(back.encode("utf-8")).hexdigest()
    if mode != 0o644:
        print(f"output mode is {oct(mode)}, expected 0o644", file=sys.stderr)
        return 1
    if back != line + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"entry.txt: {len(line)} chars, md5 {digest}, mode {oct(mode)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
