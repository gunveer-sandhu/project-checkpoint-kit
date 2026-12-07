#!/usr/bin/env python3
"""Initialize and structurally check portable project context (Python 3.10+)."""

import argparse
import csv
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sys
import unicodedata

FILES = ("START_HERE.md", "STATE.md", "HANDOFF.md", "WORK.csv")
COLUMNS = ("id", "title", "status", "owner", "scope", "updated_at", "next_action", "evidence", "blocker")
STATUSES = {"planned", "in_progress", "blocked", "done", "cancelled"}
TEMPLATES = Path(__file__).resolve().parent.parent / "assets" / "templates"


def project_name(value):
    """Keep user text on one Markdown line; never evaluate it as code."""
    if any(unicodedata.category(c).startswith("C") or c in "\u2028\u2029" for c in value):
        raise ValueError("Project name must be a single line without control characters.")
    value = value.strip()
    if not value or len(value) > 120:
        raise ValueError("Project name must contain 1–120 characters.")
    return re.sub(r"([\\`*_{}\[\]<>#|()])", r"\\\1", value)


def initialize(root, name):
    """Create a new context folder only; never merge with existing state."""
    root = Path(root).expanduser()
    safe_name = project_name(name)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Project root must be an existing directory, not a symlink.")
    destination = root / ".context"
    if destination.exists() or destination.is_symlink():
        raise ValueError(f"Refusing to overwrite existing destination: {destination}")
    replacements = {
        "PROJECT_NAME": safe_name,
        "UTC_NOW": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
    }
    rendered = {}
    for filename in FILES:
        source = TEMPLATES / filename
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"Missing or unsafe bundled template: {filename}")
        template = source.read_text(encoding="utf-8-sig")
        rendered[filename] = re.sub(
            r"\{\{(PROJECT_NAME|UTC_NOW)\}\}",
            lambda match: replacements[match.group(1)],
            template,
        )
    # Exclusive mkdir closes the race with a competing initializer. All templates
    # are read first. A later I/O error leaves a visible partial folder for repair.
    destination.mkdir()
    for filename, content in rendered.items():
        with (destination / filename).open("x", encoding="utf-8", newline="") as stream:
            stream.write(content)
    return destination.resolve()


def check(context_dir):
    """Check structure only; evidence content and task completion need an agent."""
    directory = Path(context_dir).expanduser()
    errors = []
    result = {"ok": False, "context_dir": str(directory.absolute()), "work_items": 0, "errors": errors}
    if directory.is_symlink() or not directory.is_dir():
        errors.append("Context path must be an existing directory, not a symlink.")
        return result
    contents = {}
    for filename in FILES:
        path = directory / filename
        if path.is_symlink() or not path.is_file():
            errors.append(f"{filename}: missing, not a regular file, or a symlink.")
            continue
        try:
            contents[filename] = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{filename}: cannot read UTF-8 text ({exc}).")
            continue
        if not contents[filename].strip():
            errors.append(f"{filename}: must not be empty.")
    if "WORK.csv" in contents:
        check_work(contents["WORK.csv"], result)
    result["ok"] = not errors
    return result


def check_work(content, result):
    import io

    errors = result["errors"]
    reader = csv.reader(io.StringIO(content, newline=""), strict=True)
    seen = set()
    try:
        if next(reader, None) != list(COLUMNS):
            errors.append("WORK.csv: header must be exactly " + ",".join(COLUMNS))
            return
        for row in reader:
            if not row:
                continue
            label = f"WORK.csv line {reader.line_num}"
            if len(row) != len(COLUMNS):
                errors.append(f"{label}: expected {len(COLUMNS)} columns, found {len(row)}.")
                continue
            item = dict(zip(COLUMNS, (value.strip() for value in row)))
            result["work_items"] += 1
            identifier = item["id"]
            if not identifier:
                errors.append(f"{label}: id is required.")
            elif identifier in seen:
                errors.append(f"{label}: duplicate id {identifier!r}.")
            seen.add(identifier)
            if not item["title"]:
                errors.append(f"{label}: title is required.")
            status = item["status"]
            if status not in STATUSES:
                errors.append(f"{label}: unknown status {status!r}.")
            required = {
                "planned": ("next_action",),
                "in_progress": ("owner", "scope", "next_action"),
                "blocked": ("blocker", "next_action"),
                "done": ("evidence", "scope"),
                "cancelled": ("blocker",),
            }.get(status, ())
            for field in required:
                if not item[field]:
                    errors.append(f"{label}: {status} requires {field}.")
            try:
                stamp = item["updated_at"]
                stamp = stamp[:-1] + "+00:00" if stamp.endswith("Z") else stamp
                parsed = datetime.fromisoformat(stamp)
                if parsed.tzinfo is None or parsed.utcoffset() is None:
                    raise ValueError("timezone missing")
                if parsed > datetime.now(timezone.utc) + timedelta(days=1):
                    raise ValueError("more than 24 hours in the future")
            except ValueError as exc:
                errors.append(f"{label}: updated_at requires an ISO 8601 timestamp with timezone ({exc}).")
    except csv.Error as exc:
        errors.append(f"WORK.csv line {reader.line_num}: malformed CSV ({exc}).")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create .context in an existing project directory.")
    init.add_argument("project_root", type=Path)
    init.add_argument("--name", required=True)
    validate = commands.add_parser("check", help="Check local structure; does not verify evidence truth.")
    validate.add_argument("context_dir", type=Path)
    validate.add_argument("--json", action="store_true", help="Emit a machine-readable result.")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            destination = initialize(args.project_root, args.name)
            print(f"Created {destination}")
            print("Fill in the project objective and next action before working.")
            return 0
        result = check(args.context_dir)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print("Structure checks passed." if result["ok"] else "Structure checks failed.")
            for error in result["errors"]:
                print(f"- {error}")
            print("These checks do not verify evidence truth, freshness, or actual completion.")
        return 0 if result["ok"] else 1
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
