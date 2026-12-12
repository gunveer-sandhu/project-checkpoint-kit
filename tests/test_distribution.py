"""Verify that the skill folder works without the rest of this repository."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


SKILL = Path(__file__).resolve().parents[1] / "skills" / "project-checkpoint-kit"


class DistributionTests(unittest.TestCase):
    def test_portable_skill(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp).resolve()
            skill = project / ".agents" / "skills" / SKILL.name
            shutil.copytree(SKILL, skill)
            self.assertTrue((skill / "SKILL.md").is_file())
            for doc in skill.rglob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                    url = urlsplit(link)
                    if url.scheme or url.netloc or not url.path:
                        continue
                    with self.subTest(document=doc.name, link=link):
                        target = (doc.parent / unquote(url.path)).resolve()
                        self.assertTrue(target.is_relative_to(skill))
                        self.assertTrue(target.exists())

            helper = [sys.executable, "-B", str(skill / "scripts" / "context.py")]
            subprocess.run(helper + ["init", ".", "--name", "Orchard"], cwd=project, check=True)
            subprocess.run(helper + ["check", ".context"], cwd=project, check=True)
