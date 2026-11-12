"""Stop hook: prove-it, as a nudge.

If files were changed in this turn and nothing was looked at afterwards
(no command run, no file read), the agent is asked once to witness the
result or to say plainly that it is unverified. It is never asked twice
in a row, so it cannot loop.
"""
from _common import emit, is_real_prompt, read_input, tool_uses, transcript_lines

CHANGES = {"Edit", "Write", "NotebookEdit"}
WITNESSES = {"Bash", "PowerShell", "Read", "Grep", "Glob"}

REASON = (
    "Prove it: files changed in this turn and nothing was checked afterwards. "
    "Either witness the result (run it, or read the file back) and show what you saw, "
    "including anything that broke, or tell the person plainly that it is unverified. "
    "Your choice; then you may stop."
)


def main() -> None:
    data = read_input()
    if data.get("stop_hook_active"):
        emit({})
    turn = []
    for entry in transcript_lines(data):
        if is_real_prompt(entry):
            turn = []
        for block in tool_uses(entry):
            turn.append(block.get("name", ""))
    last_change = max((i for i, n in enumerate(turn) if n in CHANGES), default=-1)
    last_witness = max((i for i, n in enumerate(turn) if n in WITNESSES), default=-1)
    if last_change > last_witness:
        emit({"decision": "block", "reason": REASON})
    emit({})


if __name__ == "__main__":
    main()
