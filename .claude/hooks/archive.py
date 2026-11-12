"""Archive a file or folder instead of deleting it.

Usage: python .claude/hooks/archive.py <path> [<path> ...]
Moves each path to _archive/<original relative path>.<timestamp> inside the project.
"""
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path


def main() -> int:
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or ".").resolve()
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    status = 0
    for arg in sys.argv[1:]:
        src = Path(arg).resolve()
        try:
            rel = src.relative_to(root)
        except ValueError:
            print(f"NOT ARCHIVED (outside the project): {src}")
            status = 1
            continue
        if not src.exists():
            print(f"NOT ARCHIVED (does not exist): {rel}")
            status = 1
            continue
        if not rel.parts or rel.parts[0] in (".git", "_archive"):
            print(f"NOT ARCHIVED (protected): {rel}")
            status = 1
            continue
        dest = root / "_archive" / rel.parent / f"{rel.name}.{stamp}"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), str(dest))
        print(f"Archived: {rel} -> {dest.relative_to(root)}")
    return status


if __name__ == "__main__":
    sys.exit(main())
