"""Shared helpers for the hooks in this folder. Standard library only."""
import json
import os
import sys
from pathlib import Path


def read_input() -> dict:
    """Hook input arrives as JSON on stdin. Anything unreadable becomes {}."""
    try:
        return json.loads(sys.stdin.read() or "{}")
    except Exception:
        return {}


def project_dir(data: dict) -> Path:
    return Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or ".").resolve()


def emit(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj))
    sys.exit(0)


def transcript_lines(data: dict):
    """Yield parsed transcript entries; silently skip what cannot be read."""
    path = data.get("transcript_path")
    if not path or not os.path.exists(path):
        return
    with open(path, encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            try:
                yield json.loads(line)
            except Exception:
                continue


def is_real_prompt(entry: dict) -> bool:
    """A message the person typed, not a tool result or injected skill text."""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return False
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        return True
    if isinstance(content, list):
        return not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content)
    return False


def tool_uses(entry: dict):
    if entry.get("type") != "assistant" or entry.get("isSidechain"):
        return
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, list):
        for block in content:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                yield block
