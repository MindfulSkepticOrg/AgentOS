"""Offline checks for the client-to-governance handoff."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
GOV = ROOT / "governance"


class BootstrapTests(unittest.TestCase):
    def setUp(self):
        guide = (ROOT / "clients/CODEX.md").read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)\n```$", guide, re.M | re.S)
        self.assertEqual(len(blocks), 1)
        self.block = blocks[0]

    def test_sources_and_entry_point(self):
        self.assertEqual(re.findall(r"^- (.+: <[^>]+>)$", self.block, re.M), [
            "Governance: <PINNED_UPSTREAM_URL>",
            "Instance: <PRIVATE_REPOSITORY_URL>",
        ])
        for name in ("HUMAN_MANDATES.md", "CONSTITUTION.md", "PROJECTS.md",
                     "SOFTWARE.md", "compatibility.json"):
            self.assertIn(name, self.block)
            self.assertTrue((GOV / name).is_file(), name)
        constitution = (GOV / "CONSTITUTION.md").read_text(encoding="utf-8")
        heading = "Establish governing evidence"
        self.assertIn(heading, self.block)
        self.assertIn("## " + heading, constitution.splitlines())

    def test_startup_and_failure_boundaries(self):
        sections = re.split(r"^## (.+)$", self.block, flags=re.M)
        self.assertEqual(sections[1::2], [
            "Trusted sources", "Repository roles", "Required startup procedure",
            "Applying governance", "Verification failure",
        ])
        _, roles, startup, apply, failure = sections[2::2]
        self.assertIn("Only the Owner", roles)
        self.assertIn("after context loss", startup)
        steps = re.findall(r"^([0-9]+)\. (.+)$", startup, re.M)
        self.assertEqual([n for n, _ in steps], list("12345"))
        for (_, text), marker in zip(steps, [
            "read-only", "Git blob ID", "in full", "Verify Instance", "SOFTWARE.md",
        ]):
            self.assertIn(marker, text)
        self.assertIn("Before each operation", apply)
        self.assertIn("Recheck compliance", apply)
        self.assertIn("authorized diagnosis and reporting", failure)

    def test_operations_stay_in_governance(self):
        for name, markers in {
            "CONSTITUTION.md": ("SETTINGS.md", "DELEGATIONS.md",
                                "supported_configuration_schemas", "user/memory/INDEX.md"),
            "SOFTWARE.md": ("git merge --ff-only", "reviewed PR", "Rebase and merge"),
        }.items():
            policy = (GOV / name).read_text(encoding="utf-8")
            for marker in markers:
                with self.subTest(marker=marker):
                    self.assertIn(marker, policy)
                    self.assertNotIn(marker, self.block)
        self.assertNotRegex(self.block, r"(?i)\bPRs?\b|pull requests?|fast-forward")
