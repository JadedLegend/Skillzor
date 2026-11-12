"""Compost nudges.

  python compost.py start   SessionStart: point the agent at the newest compost.
  python compost.py stop    Stop: once per session, when the session has run long
                            and no compost was written, ask the agent to offer one.
"""
import os
import re
import sys
from pathlib import Path

from _common import emit, is_real_prompt, project_dir, read_input, transcript_lines

LONG_SESSION_PROMPTS = 8  # how many things the person has said before a session counts as long

OFFER = (
    "This session has run long and no compost has been written. Before stopping, offer the "
    "person a compost: What Was Alive Here / What Was Decided / What Was Left Open / What Can "
    "Be Released, saved in the project as compost-<agent>-<YYYY-MM-DD>.md. Offer it; do not "
    "impose it. If they decline, carry on. You will not be asked again this session."
)


def composts(root: Path):
    found = [p for p in list(root.glob("*compost*.md")) + list(root.glob("compost/*.md")) if p.is_file()]

    def key(p: Path):
        m = re.search(r"\d{4}-\d{2}-\d{2}", p.name)
        return (m.group(0) if m else "", p.stat().st_mtime)

    return sorted(found, key=key)


def start(data: dict) -> None:
    root = project_dir(data)
    found = composts(root)
    if not found:
        emit({})
    newest = found[-1].relative_to(root).as_posix()
    emit(
        {
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": (
                    f"Newest compost in this project: {newest} ({len(found)} in total). "
                    "If this session continues earlier work, read it before acting."
                ),
            }
        }
    )


def stop(data: dict) -> None:
    if data.get("stop_hook_active"):
        emit({})
    root = project_dir(data)
    state = root / ".claude" / "hooks" / ".state"
    marker = state / f"compost-offered-{data.get('session_id', 'unknown')}"
    if marker.exists():
        emit({})
    prompts = sum(1 for e in transcript_lines(data) if is_real_prompt(e))
    if prompts < LONG_SESSION_PROMPTS:
        emit({})
    transcript = data.get("transcript_path")
    started = os.path.getctime(transcript) if transcript and os.path.exists(transcript) else 0
    if any(p.stat().st_mtime > started for p in composts(root)):
        emit({})
    state.mkdir(parents=True, exist_ok=True)
    marker.write_text("offered\n", encoding="utf-8")
    emit({"decision": "block", "reason": OFFER})


if __name__ == "__main__":
    payload = read_input()
    (start if sys.argv[1:2] == ["start"] else stop)(payload)
