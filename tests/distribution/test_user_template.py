"""Run only against the distribution, never against live private records."""
from pathlib import Path
import unittest

USER = Path(__file__).resolve().parents[2] / "user"
TEMPLATES = {
    "configuration/SETTINGS.md": """# Private instance settings

| Setting | Value |
|---|---|
| Schema | 1 |
| Activation | inactive |
| Direct memory publication | disabled |
| Unattended agent publication | disabled |
""",
    "configuration/DELEGATIONS.md": """# Standing delegations

Monitoring: paused

## Monitored repositories

| Delegation ID | Repository and stable ID | Tracker | Eligibility | Pause signal | Initiation level |
|---|---|---|---|---|---|

## Delegation records
""",
    "memory/INDEX.md": """# Private memory

| Topic | Relative note link | Scope | Last confirmed |
|---|---|---|---|
""",
    "DEPLOYMENT.md": """# Private deployment record

## Current installation

| Client and date | Observed revisions and schema | Effective state and skill source | Evidence or gap |
|---|---|---|---|

## Migration and controls

| Consumer or control | Last verified date and result | Private evidence | Blocker or next check |
|---|---|---|---|

## Recovery

| Backup and restore test | Known-good revision | Rollback procedure | Authority verification |
|---|---|---|---|
""",
}


class DistributionTests(unittest.TestCase):
    def test_only_data_files(self):
        self.assertFalse(USER.is_symlink())
        files = set()
        for path in USER.rglob("*"):
            self.assertFalse(path.is_symlink())
            if not path.is_dir():
                self.assertTrue(path.is_file())
                files.add(path.relative_to(USER).as_posix())
        self.assertEqual(files, set(TEMPLATES))

    def test_no_prose_or_active_records(self):
        for name, expected in TEMPLATES.items():
            with self.subTest(name=name):
                # Avoid printing unexpected private data into a test log.
                self.assertTrue((USER / name).read_text(encoding="utf-8") == expected)
