"""Offer one Clean and Pivot nudge for a streak of recognizable check failures."""

import hashlib
import json
import os
import re
import shlex
import sqlite3
import sys
import tempfile
from contextlib import closing
from pathlib import Path

THRESHOLD = 5
NUDGE = (
    "Clean and Pivot: the same check has produced a matching failure five times. "
    "Before another edit, name the assumption those attempts shared and trace where "
    "the failure starts. Choose a different route or, if authorized, ask one read-only "
    "helper which check would distinguish two plausible causes. Keep ownership of the fix."
)
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
PYTEST_FAILURE = re.compile(
    r"^(?:FAILED|ERROR)\s+(\S+::\S+)(?:\s+-\s+(\w+(?:Error|Exception)|AssertionError)\b)?",
    re.MULTILINE,
)
PYTHON_FAILURE = re.compile(r"^(FAIL|ERROR): (.+)$", re.MULTILINE)
JS_FAILURE = re.compile(r"^\s*FAIL\s+([^\r\n]+)$", re.MULTILINE)
TS_FAILURE = re.compile(
    r"^([^\r\n]+?)(?:\(\d+,\d+\):|:\d+:\d+\s+-)\s*error (TS\d+):\s*([^\r\n]+)",
    re.MULTILINE,
)
CODEX_STATUS = re.compile(
    r"\A(?:Chunk ID: [^\r\n]+\r?\n)?(?:Wall time: [^\r\n]+\r?\n)?"
    r"Process exited with code (\d+)\r?\n(?:Original token count: \d+\r?\n)?"
    r"(?:Final output|Output):\r?\n",
)
CLAUDE_STATUS = re.compile(r"\AExit code ([1-9]\d*)\r?\n")
SCRIPT_NAMES = {"test": "test", "build": "build", "typecheck": "build", "check-types": "build"}


def check_key(command):
    """Recognize direct test or build commands with a parseable result."""
    if not isinstance(command, str) or re.search(r"[\r\n;&|<>\x60]", command):
        return None
    try:
        parts = [part.strip("'\"") for part in shlex.split(command, posix=False)]
    except ValueError:
        return None
    if not parts:
        return None
    words = [word.lower() for word in parts]
    runner = re.sub(r"\.(exe|cmd)$", "", words[0])
    if runner in {"python", "python3", "py"} and words[1:3] in (["-m", "pytest"], ["-m", "unittest"]):
        runner, parts = words[2], parts[2:]
    if runner in {"pytest", "unittest", "tsc"}:
        return ("build" if runner == "tsc" else "test", runner, *parts[1:])
    if runner not in {"npm", "pnpm", "yarn", "npx"} or len(parts) < 2:
        return None
    args = parts[1:]
    if args[0] in {"run", "exec"}:
        args = args[1:]
    if not args:
        return None
    script, *flags = args
    if script == "tsc":
        return ("build", "tsc", *flags)
    if script in {"jest", "vitest"}:
        return ("test", script, *flags)
    if runner != "npx" and script in SCRIPT_NAMES:
        return (SCRIPT_NAMES[script], runner, script, *flags)
    return None


def command_result(data, event):
    if event == "PostToolUseFailure":
        if data.get("is_interrupt") or not isinstance(data.get("error"), str):
            return None
        error = data["error"]
        status = CLAUDE_STATUS.match(error)
        if status:
            return ("claude", int(status[1]), error[status.end():])
        return None
    response = data.get("tool_response")
    if isinstance(response, dict):
        if response.get("interrupted") or response.get("is_interrupt"):
            return None
        status = response.get("exit_code")
        if type(status) is int and isinstance(response.get("output"), str):
            return ("codex", status, response["output"])
        if isinstance(response.get("stdout"), str):
            return ("claude", 0, response["stdout"])
    if isinstance(response, str):
        status = CODEX_STATUS.match(response)
        if status:
            return ("codex", int(status[1]), response[status.end():])
    return None


def failure_key(kind, output):
    output = ANSI.sub("", output)
    patterns = (PYTEST_FAILURE, PYTHON_FAILURE, JS_FAILURE) if kind == "test" else (TS_FAILURE,)
    for pattern in patterns:
        match = pattern.search(output)
        if match:
            return tuple(" ".join(field.split()) if field else "" for field in match.groups())
    return None


def digest(*fields):
    return hashlib.sha256(json.dumps(fields).encode()).hexdigest()


def record_attempt(database, scope, tool_id, check, failure):
    """Record one result atomically even when several tool calls finish together."""
    with closing(sqlite3.connect(database, timeout=2, isolation_level="IMMEDIATE")) as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS seen (
                scope TEXT, tool_id TEXT, seen_at INTEGER, PRIMARY KEY (scope, tool_id)
            );
            CREATE TABLE IF NOT EXISTS streaks (
                scope TEXT, check_id TEXT, failure TEXT, attempts INTEGER, seen_at INTEGER,
                PRIMARY KEY (scope, check_id)
            );
        """)
        with conn:
            conn.execute("DELETE FROM seen WHERE seen_at < unixepoch() - 86400")
            conn.execute("DELETE FROM streaks WHERE seen_at < unixepoch() - 86400")
            seen = conn.execute(
                "INSERT OR IGNORE INTO seen VALUES (?, ?, unixepoch())", (scope, tool_id)
            )
            if not seen.rowcount:
                return False
            if failure is None:
                conn.execute("DELETE FROM streaks WHERE scope = ? AND check_id = ?", (scope, check))
                return False
            count, = conn.execute("""
                INSERT INTO streaks VALUES (?, ?, ?, 1, unixepoch())
                ON CONFLICT (scope, check_id) DO UPDATE SET
                    attempts = CASE WHEN streaks.failure = excluded.failure
                                    THEN streaks.attempts + 1 ELSE 1 END,
                    failure = excluded.failure,
                    seen_at = excluded.seen_at
                RETURNING attempts
            """, (scope, check, failure)).fetchone()
            return count == THRESHOLD


def observe(data, database):
    event = data.get("hook_event_name")
    if event not in {"PostToolUse", "PostToolUseFailure"} or data.get("tool_name") not in {"Bash", "PowerShell"}:
        return {}
    if not all(isinstance(data.get(key), str) and data[key] for key in ("session_id", "cwd", "tool_use_id")):
        return {}
    tool_input = data.get("tool_input")
    if not isinstance(tool_input, dict) or tool_input.get("run_in_background"):
        return {}
    check = check_key(tool_input.get("command"))
    result = command_result(data, event)
    if not check or not result:
        return {}
    host, status, output = result
    failure = failure_key(check[0], output) if status else None
    if status and not failure:
        return {}
    scope = digest(host, data["session_id"], data["cwd"])
    if record_attempt(database, scope, digest(data["tool_use_id"]), digest(*check),
                      digest(*failure) if failure else None):
        return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": NUDGE}}
    return {}


def main():
    try:
        data = json.load(sys.stdin)
        directory = Path(os.environ.get("PLUGIN_DATA") or os.environ.get("CLAUDE_PLUGIN_DATA")
                         or Path(tempfile.gettempdir()) / "skillzor")
        directory.mkdir(parents=True, exist_ok=True)
        result = observe(data, directory / "pivot.sqlite3") if isinstance(data, dict) else {}
    except (ValueError, OSError, sqlite3.Error):
        result = {}
    print(json.dumps(result))


if __name__ == "__main__":
    main()
