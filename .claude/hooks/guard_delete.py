"""PreToolUse hook: deletion is paused; archive instead.

Clean-and-pivot, made mechanical. A shell command that deletes files is
denied and the agent is pointed at archive.py. Temp folders are exempt.
"""
import re

from _common import emit, read_input

DELETE_BASH = re.compile(
    r"(^|[;&|(`]|\$\(|\bsudo\s+|\bxargs\s+(-\S+\s+)*)\s*(rm|rmdir|unlink|shred)\b"
    r"|\bgit\s+clean\b"
    r"|\bfind\b.*\s-delete\b",
    re.IGNORECASE,
)
DELETE_POWERSHELL = re.compile(
    r"(^|[;|{(]|&&)\s*(Remove-Item|ri|rm|rmdir|rd|del|erase)\b|\bgit\s+clean\b",
    re.IGNORECASE,
)
TEMP = re.compile(r"/tmp/|\\temp\\|/temp/|appdata[\\/]local[\\/]temp|scratchpad|\$env:temp|\$tmpdir", re.IGNORECASE)

REASON = (
    "Deletion is paused in this project. Archive instead: "
    'python .claude/hooks/archive.py "<path>" moves it to _archive/ with a timestamp, '
    "so nothing is lost. If it truly has to be deleted, ask the person first."
)


def main() -> None:
    data = read_input()
    tool = data.get("tool_name", "")
    command = (data.get("tool_input") or {}).get("command") or ""
    pattern = DELETE_POWERSHELL if tool == "PowerShell" else DELETE_BASH
    if not pattern.search(command) or TEMP.search(command):
        emit({})
    emit(
        {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": REASON,
            }
        }
    )


if __name__ == "__main__":
    main()
