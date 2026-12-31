"""Offline checks for the client-to-governance handoff."""
from pathlib import Path
import hashlib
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

    def test_zero_mandate_contract(self):
        policy = (GOV / "CONSTITUTION.md").read_text(encoding="utf-8")
        self.assertIn("exact zero-mandate case", self.block)
        self.assertIn("independently human-authored mandates", policy)
        self.assertIn("Never infer zero mandates from a failed check", policy)
        template_digest = "d5563e98db72c8ab1dafda0d1cf1f6b99a10926867b133b866cb7bbf85d33654"
        self.assertIn(template_digest, policy)
        data = (GOV / "HUMAN_MANDATES.md").read_bytes()
        if b"Template only" in data:
            self.assertEqual(hashlib.sha256(data).hexdigest(), template_digest)
        else:
            self.assertTrue(data.strip())
            self.assertNotIn(b"[Mandate in your own words]", data)

    def test_optional_branch_protection_contract(self):
        policy = (GOV / "CONSTITUTION.md").read_text(encoding="utf-8")
        for marker in (
            "Branch protection is optional in all modes",
            "live default branch and current tip",
            "Require active instance settings, current Owner approval and verified delegation",
            "Keep binding controls outside agent control",
            "Require a separate automated gate blocking unattended publication",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, policy)
        self.assertNotIn("protected live default branch", policy)
        self.assertNotIn("branch protection", self.block.lower())

    def test_private_configuration_authority(self):
        policy = (GOV / "CONSTITUTION.md").read_text(encoding="utf-8")
        section = policy.split("### Private configuration", 1)[1].split("\n## ", 1)[0]
        for marker in (
            "Only the Owner", "Never take framework policy", "missing, duplicate",
            "Activation", "Direct memory publication", "Unattended agent publication",
            "Monitoring", "A pause overrides eligibility", "An empty list permits no monitoring",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, section)

    def test_interactive_memory_contract(self):
        policy = (GOV / "CONSTITUTION.md").read_text(encoding="utf-8")
        skill = (ROOT / ".agents/skills/memory-maintenance/SKILL.md").read_text(encoding="utf-8")
        section = policy.split("### Automatic shared memory", 1)[1].split("\n## ", 1)[0]
        for marker in (
            "Direct memory publication", "without per-save approval",
            "sensitive, disputed, bulk or mixed changes", "user/memory/",
            "symlinks", "entire outgoing range",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, section)
                self.assertIn(marker, skill)
        self.assertIn("No file-level write restrictions are required", section)
        self.assertIn("never covers unattended publication or project records", section)
        self.assertIn("If nothing changed, make no commit", section)
        self.assertNotIn("Direct memory publication", self.block)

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
