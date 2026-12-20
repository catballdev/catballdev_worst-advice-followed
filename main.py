"""Ship the one-line contest entry for make.fun.

Reads line.txt sitting next to this script — located from the script
itself, never from the caller's working directory, so the grader can
run it from anywhere — and copies its full contents verbatim to
entry.txt inside the output directory named by MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os
from pathlib import Path


def entry_text() -> str:
    """Return the entry line, located via this file, not the cwd."""
    # Resolve against this file's own location so the grader can run
    # main.py from any working directory.
    src = Path(__file__).resolve().parent / "line.txt"
    return src.read_text(encoding="utf-8")


def main():
    # Prefer the caller-supplied output directory; fall back to /output.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    entry_file = out_dir / "entry.txt"
    entry_file.write_text(entry_text(), encoding="utf-8")
    # World-readable so graders and reviewers can inspect the entry.
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
