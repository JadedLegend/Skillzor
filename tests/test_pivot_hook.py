import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "engines/shared/hooks/pivot.py"
spec = importlib.util.spec_from_file_location("pivot", HOOK)
pivot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pivot)


class PivotTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.database = Path(self.temp.name) / "pivot.sqlite3"

    def event(self, attempt, *, claude=False, command="python -m pytest -q",
              result="FAILED tests/test_cart.py::test_total - AssertionError: assert 1 == 2",
              code=1, session="session", cwd="/project"):
        data = {
            "session_id": session, "cwd": cwd, "tool_name": "Bash",
            "tool_use_id": str(attempt), "tool_input": {"command": command},
            "hook_event_name": "PostToolUse",
        }
        if claude:
            if code:
                data.update(hook_event_name="PostToolUseFailure",
                            error=f"Exit code {code}\n{result}", is_interrupt=False)
            else:
                data["tool_response"] = {"stdout": result}
        else:
            data["tool_response"] = (
                f"Chunk ID: sample\nWall time: 0.1 seconds\nProcess exited with code {code}\n"
                f"Original token count: 25\nOutput:\n{result}"
            )
        return data

    def test_fifth_matching_failure_nudges_once_in_each_host(self):
        for claude in (False, True):
            with self.subTest(claude=claude):
                for attempt in range(1, 8):
                    data = self.event(
                        attempt, claude=claude, command="pytest -q" if attempt % 2 else "python -m pytest  -q",
                        result=f"FAILED tests/test_cart.py::test_total - AssertionError: assert {attempt} == 20",
                    )
                    nudge = pivot.observe(data, self.database)
                    self.assertEqual(bool(nudge), attempt == 5)
                    if nudge:
                        self.assertIn("read-only", nudge["hookSpecificOutput"]["additionalContext"])
                        self.assertEqual(nudge["hookSpecificOutput"]["hookEventName"], data["hook_event_name"])
                        self.assertNotIn("decision", nudge)

    def test_success_resets_check_but_old_events_still_do_not_count(self):
        for claude in (False, True):
            for attempt in range(1, 5):
                self.assertFalse(pivot.observe(self.event(attempt, claude=claude), self.database))
            self.assertFalse(pivot.observe(self.event(5, claude=claude, code=0, result="1 passed"), self.database))
            self.assertFalse(pivot.observe(self.event(1, claude=claude), self.database))
            for attempt in range(6, 10):
                self.assertFalse(pivot.observe(self.event(attempt, claude=claude), self.database))
            self.assertTrue(pivot.observe(self.event(10, claude=claude), self.database))

    def test_other_sessions_commands_and_telemetry_do_not_count(self):
        for _ in range(6):
            self.assertFalse(pivot.observe(self.event(1), self.database))
        for attempt in range(2, 5):
            self.assertFalse(pivot.observe(self.event(attempt), self.database))
        self.assertFalse(pivot.observe(self.event(5, session="other-session"), self.database))
        self.assertFalse(pivot.observe(self.event(5, cwd="/elsewhere"), self.database))
        self.assertFalse(pivot.observe(self.event(5, command="git status"), self.database))
        interrupted = self.event(5, claude=True)
        interrupted["is_interrupt"] = True
        self.assertFalse(pivot.observe(interrupted, self.database))
        running = self.event(5)
        running["tool_response"] = "Process running with session ID 1234\nOutput:\nwaiting"
        self.assertFalse(pivot.observe(running, self.database))
        background = self.event(5, code=0)
        background["tool_input"]["run_in_background"] = True
        self.assertFalse(pivot.observe(background, self.database))
        self.assertTrue(pivot.observe(self.event(5), self.database))

    def test_changed_failure_in_the_same_check_restarts_count(self):
        for attempt in range(1, 5):
            self.assertFalse(pivot.observe(self.event(attempt), self.database))
        self.assertFalse(pivot.observe(
            self.event(5, result="FAILED tests/test_other.py::test_order - AssertionError: wonky"),
            self.database,
        ))
        self.assertFalse(pivot.observe(self.event(6), self.database))

    def test_build_diagnostic_groups_shifted_line_and_column(self):
        for attempt in range(1, 6):
            data = self.event(attempt, command="npm run build",
                              result=f"src/cart.ts({attempt},3): error TS2322: incompatible type")
            self.assertEqual(bool(pivot.observe(data, self.database)), attempt == 5)

    def test_simultaneous_finishes_emit_a_single_nudge(self):
        attempts = [self.event(number) for number in range(1, 10)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(lambda event: pivot.observe(event, self.database), attempts))
        self.assertEqual(sum(bool(result) for result in results), 1)

    def test_command_protocol(self):
        env = dict(os.environ, PLUGIN_DATA=self.temp.name)
        for attempt in range(1, 6):
            result = subprocess.run(
                [sys.executable, str(HOOK)], input=json.dumps(self.event(attempt)),
                capture_output=True, text=True, env=env, check=True,
            )
            self.assertFalse(result.stderr)
            self.assertEqual(bool(json.loads(result.stdout)), attempt == 5)


class PackageTests(unittest.TestCase):
    def test_zip_layout_and_trimmed_skills(self):
        with tempfile.TemporaryDirectory() as temp:
            subprocess.run(
                [sys.executable, str(ROOT / "skillzor-artifacts/build_plugins.py"), "--output", temp],
                cwd=ROOT, check=True, capture_output=True, text=True,
            )
            expected_skills = {p.parent.name for p in (ROOT / "core").glob("*/SKILL.md")}
            for name in ("core", "claude", "codex"):
                path, = Path(temp).glob(f"skillzor-{name}-*.zip")
                with ZipFile(path) as pack:
                    self.assertIsNone(pack.testzip())
                    names = pack.namelist()
                    self.assertEqual(len(names), len(set(names)))
                    if name == "core":
                        self.assertEqual(
                            {Path(p).parent.name for p in names if p.endswith("/SKILL.md")},
                            expected_skills | {"skillzor-map"},
                        )
                        self.assertIn("skills/clean-and-pivot/references/pivot-examples.md", names)
                        self.assertIn("skills/constraint-design/references/the_discipline_of_removal.md", names)
                        self.assertIn("skills/multi-lens-synthesis/references/holding_disagreement.md", names)
                        continue
                    self.assertEqual(pack.read("hooks/pivot.py"), HOOK.read_bytes())
                    hooks = json.loads(pack.read("hooks/hooks.json"))["hooks"]
                    self.assertIn("PostToolUse", hooks)
                    if name == "claude":
                        self.assertIn("PostToolUseFailure", hooks)
                    else:
                        self.assertIn("SessionStart", hooks)


if __name__ == "__main__":
    unittest.main()
