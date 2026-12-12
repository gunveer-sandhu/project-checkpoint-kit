"""Behavioral checks for safe scaffolding and structural context validation."""

import csv
from datetime import datetime, timedelta, timezone
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = Path(os.environ.get("AGENT_CONTROL_ROOM_SKILL_DIR", ROOT / "skills" / "project-checkpoint-kit"))
SCRIPT = SKILL_DIR / "scripts" / "context.py"
spec = importlib.util.spec_from_file_location("context", SCRIPT)
context = importlib.util.module_from_spec(spec)
spec.loader.exec_module(context)


class ContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.templates = self.root / "templates"
        self.templates.mkdir()
        for name in context.FILES[:-1]:
            (self.templates / name).write_text("# {{PROJECT_NAME}}\nUpdated: {{UTC_NOW}}\n", encoding="utf-8")
        (self.templates / "WORK.csv").write_text(",".join(context.COLUMNS) + "\n", encoding="utf-8")
        self.template_patch = patch.object(context, "TEMPLATES", self.templates)
        self.template_patch.start()

    def tearDown(self):
        self.template_patch.stop()
        self.tmp.cleanup()

    def initialize(self, name="Research project"):
        return context.initialize(self.project, name)

    def row(self, **changes):
        result = dict.fromkeys(context.COLUMNS, "")
        result.update(id="W-1", title="Review source", status="planned", updated_at="2026-01-01T00:00:00Z", next_action="Read the supplied paper")
        result.update(changes)
        return result

    def write_rows(self, directory, rows):
        with (directory / "WORK.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=context.COLUMNS)
            writer.writeheader()
            writer.writerows(rows)

    def test_init_creates_only_expected_files_and_checks(self):
        directory = self.initialize()
        self.assertEqual(set(p.name for p in directory.iterdir()), set(context.FILES))
        self.assertIn("Research project", (directory / "START_HERE.md").read_text())
        self.assertNotIn("{{UTC_NOW}}", (directory / "STATE.md").read_text())
        self.assertTrue(context.check(directory)["ok"])

    def test_existing_context_refused_without_changing_bytes(self):
        directory = self.initialize()
        (directory / "STATE.md").write_text("User-maintained state", encoding="utf-8")
        before = {p.name: p.read_bytes() for p in directory.iterdir()}
        with self.assertRaises(ValueError):
            self.initialize("Replacement")
        self.assertEqual(before, {p.name: p.read_bytes() for p in directory.iterdir()})

    def test_empty_existing_destination_refused(self):
        (self.project / ".context").mkdir()
        with self.assertRaises(ValueError):
            self.initialize()

    def test_missing_project_or_template_leaves_no_context(self):
        with self.assertRaises(ValueError):
            context.initialize(self.root / "missing", "Name")
        (self.templates / "STATE.md").unlink()
        with self.assertRaises(ValueError):
            self.initialize()
        self.assertFalse((self.project / ".context").exists())

    def test_names_are_literal_and_markdown_escaped(self):
        marker = self.root / "must-not-exist"
        # Keep the input below the name limit even under a long temp directory.
        name = '<x> [link](file) `x` $(touch "$PCK_MARKER")'
        with patch.dict(os.environ, {"PCK_MARKER": str(marker)}):
            directory = self.initialize(name)
        text = (directory / "STATE.md").read_text()
        self.assertIn(r"\<x\>", text)
        self.assertIn(r"\[link\]\(file\)", text)
        self.assertIn(r"$PCK\_MARKER", text)
        self.assertFalse(marker.exists())

    def test_substitutions_are_not_recursive(self):
        directory = self.initialize("{{UTC_NOW}}")
        text = (directory / "STATE.md").read_text()
        self.assertIn(r"\{\{UTC\_NOW\}\}", text)

    def test_invalid_names_create_nothing(self):
        for name in ("", " ", "x\ny", "Name\n", "x\ty", "x\u2028y", "a" * 121):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.initialize(name)
        self.assertFalse((self.project / ".context").exists())

    def test_symlinks_are_refused(self):
        destination = self.project / ".context"
        try:
            destination.symlink_to(self.root / "missing", target_is_directory=True)
        except OSError as exc:
            if getattr(exc, "winerror", None) == 1314:
                self.skipTest("This Windows account cannot create symlinks.")
            raise
        with self.assertRaises(ValueError):
            self.initialize()
        self.assertFalse(context.check(destination)["ok"])
        destination.unlink()
        directory = self.initialize()
        state = directory / "STATE.md"
        state.unlink()
        state.symlink_to(self.templates / "STATE.md")
        self.assertFalse(context.check(directory)["ok"])

    def test_every_status_valid_example(self):
        directory = self.initialize()
        self.write_rows(directory, [
            self.row(id="W-1"),
            self.row(id="W-2", status="in_progress", owner="agent-a", scope="source-a"),
            self.row(id="W-3", status="blocked", blocker="Source unavailable"),
            self.row(id="W-4", status="done", scope="source-a", evidence="results.md", next_action=""),
            self.row(id="W-5", status="cancelled", blocker="Scope removed", next_action=""),
        ])
        result = context.check(directory)
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["work_items"], 5)

    def test_status_specific_requirements(self):
        directory = self.initialize()
        for changes, message in [
            ({"status": "done"}, "requires evidence"),
            ({"status": "done", "evidence": "result.md"}, "requires scope"),
            ({"status": "in_progress"}, "requires owner"),
            ({"status": "blocked"}, "requires blocker"),
            ({"status": "cancelled"}, "requires blocker"),
            ({"next_action": ""}, "requires next_action"),
            ({"status": "partial"}, "unknown status"),
            ({"title": ""}, "title is required"),
        ]:
            with self.subTest(changes=changes):
                self.write_rows(directory, [self.row(**changes)])
                self.assertIn(message, "\n".join(context.check(directory)["errors"]))

    def test_duplicate_and_empty_ids(self):
        directory = self.initialize()
        self.write_rows(directory, [self.row(), self.row(), self.row(id="")])
        errors = "\n".join(context.check(directory)["errors"])
        self.assertIn("duplicate id", errors)
        self.assertIn("id is required", errors)

    def test_timestamp_requires_timezone_and_rejects_far_future(self):
        directory = self.initialize()
        future = (datetime.now(timezone.utc) + timedelta(days=3)).isoformat()
        for stamp in ("", "not-a-date", "2026-01-01", "2026-01-01T00:00:00", future):
            with self.subTest(stamp=stamp):
                self.write_rows(directory, [self.row(updated_at=stamp)])
                self.assertFalse(context.check(directory)["ok"])

    def test_bom_and_quoted_multiline_csv(self):
        directory = self.initialize()
        self.write_rows(directory, [self.row(title="A, B", next_action="First step\nSecond step")])
        work = directory / "WORK.csv"
        work.write_bytes(b"\xef\xbb\xbf" + work.read_bytes())
        self.assertTrue(context.check(directory)["ok"])

    def test_malformed_csv_and_column_counts(self):
        directory = self.initialize()
        for body in ("bad,header\n", ",".join(context.COLUMNS) + "\nshort,row\n", ",".join(context.COLUMNS) + '\n"unclosed'):
            with self.subTest(body=body):
                (directory / "WORK.csv").write_text(body, encoding="utf-8")
                self.assertFalse(context.check(directory)["ok"])

    def test_check_is_read_only_and_json_machine_readable(self):
        directory = self.initialize()
        self.write_rows(directory, [self.row(status="done")])
        before = {p.name: p.read_bytes() for p in directory.iterdir()}
        process = subprocess.run([sys.executable, str(SCRIPT), "check", str(directory), "--json"], capture_output=True, text=True)
        self.assertEqual(process.returncode, 1)
        self.assertFalse(json.loads(process.stdout)["ok"])
        self.assertEqual(before, {p.name: p.read_bytes() for p in directory.iterdir()})


if __name__ == "__main__":
    unittest.main()
