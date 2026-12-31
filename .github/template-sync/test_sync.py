"""Offline fixtures with two unrelated Git histories and a simulated GitHub transport."""
import base64
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from urllib.error import HTTPError
from unittest.mock import patch

import sync

REPO = "example/private"
TAG = "v1.0.0"


class AuthenticationTests(unittest.TestCase):
    def test_workflow_credentials(self):
        env = {"SYNC_ENABLED": "true", "GITHUB_REPOSITORY": REPO,
               "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REF": "refs/heads/main",
               "DEFAULT_BRANCH": "main", "GITHUB_SHA": "a" * 40, "GH_TOKEN": "local"}
        for mode in ("check", "publish"):
            for secret in ("", "read-only"):
                with self.subTest(mode=mode, secret=secret), patch.dict(
                    os.environ, dict(env, AGENTOS_UPSTREAM_TOKEN=secret,
                                     AGENTOS_TEMPLATE_SYNC_SCOPE="framework",
                                     AGENTOS_WORKFLOW_WRITER="writer"), clear=True
                ), patch.object(sync.sys, "argv", ["sync.py", mode]), patch.object(
                    sync, "run", return_value=False
                ) as run:
                    sync.main()
                    local, upstream = run.call_args.args[:2]
                    expected = "Bearer writer" if mode == "publish" else "Bearer local"
                    self.assertEqual(local.headers["Authorization"], expected)
                    self.assertEqual(upstream.root, "https://api.github.com/repos/" + sync.SOURCE)
                    self.assertEqual(upstream.headers.get("Authorization"),
                                     "Bearer read-only" if secret else None)
                    with self.assertRaises(sync.Stop):
                        upstream("/git/refs", {})

    def test_upstream_token_rejected_for_installation(self):
        with self.assertRaises(sync.Stop):
            sync.API(REPO, "local", upstream_token="read-only")

    def test_denied_upstream_read_stops_without_retry(self):
        upstream = sync.API(sync.SOURCE, upstream_token="expired")
        with patch.object(sync.urllib.request, "build_opener") as opener:
            request = opener.return_value.open
            request.side_effect = HTTPError(upstream.root, 401, "Denied", {}, None)
            with self.assertRaises(HTTPError):
                sync.release(upstream)
            request.assert_called_once()
            self.assertEqual(request.call_args.args[0].get_header("Authorization"), "Bearer expired")


class GitAPI:
    def git(self, *args, data=None):
        return subprocess.check_output(["git", "-C", self.folder, "-c", "user.name=Fixture",
                                        "-c", "user.email=test@example.invalid", *args], input=data)

    def __init__(self, folder, files):
        self.folder = folder
        self.git("init", "-q", "-b", "main")
        for path, content in files.items():
            f = Path(folder, path)
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(content)
        self.git("add", ".")
        self.git("commit", "-qm", "initial")
        self.sha = self.git("rev-parse", "HEAD").decode().strip()
        self.private = True
        self.writes = []
        self.reads = []
        self.prs = []
        self.branch = None
        self.change = False
        self.inject = False

    def __call__(self, path="", body=None):
        if body is not None:
            self.writes.append(path)
        last = path.split("?")[0].rsplit("/", 1)[-1]
        if path == "":
            return {"default_branch": "main", "full_name": REPO, "private": self.private}
        if path == "/releases/latest":
            return {"draft": False, "prerelease": False, "tag_name": TAG}
        if path.startswith("/git/ref/"):
            sha = self.branch if sync.PREFIX in path else self.sha
            if self.change and self.writes:
                sha = "0" * 40
            return {"object": {"sha": sha, "type": "commit"}}
        if path.startswith("/git/commits/"):
            tree = self.git("rev-parse", last + "^{tree}").decode().strip()
            return {"sha": last, "tree": {"sha": tree}}
        if path.startswith("/git/trees/"):
            entries = []
            for line in self.git("ls-tree", "-lr", last).decode().splitlines():
                mode, kind, sha, size, name = line.split()
                entries.append(dict(path=name, sha=sha, mode=mode, type=kind, size=int(size)))
            return dict(sha=last, tree=entries, truncated=False)
        if path.startswith("/git/blobs/"):
            raw = self.git("cat-file", "blob", last)
            self.reads.append(raw)
            return dict(sha=last, encoding="base64", content=base64.b64encode(raw).decode())
        if path.startswith("/pulls?"):
            return self.prs
        if path == "/git/blobs":
            data = base64.b64decode(body["content"])
            return {"sha": self.git("hash-object", "-w", "--stdin", data=data).decode().strip()}
        if path == "/git/trees":
            self.git("read-tree", body["base_tree"])
            for item in body["tree"]:
                if item["sha"] is None:
                    self.git("update-index", "--force-remove", item["path"])
                else:
                    self.git("update-index", "--add", "--cacheinfo", item["mode"], item["sha"], item["path"])
            if self.inject:
                self.git("update-index", "--force-remove", "user/memory/private.md")
            return {"sha": self.git("write-tree").decode().strip()}
        if path == "/git/commits":
            sha = self.git("commit-tree", body["tree"], "-p", body["parents"][0],
                           "-m", body["message"]).decode().strip()
            return {"sha": sha}
        if path == "/git/refs":
            self.branch = body["sha"]
            self.git("update-ref", body["ref"], self.branch, "")
            return {}
        if path == "/pulls":
            pr = dict(head=dict(sha=self.branch, ref=body["head"]), base=dict(sha=self.sha), number=1)
            self.prs.append(pr)
            return pr
        raise AssertionError(path)


class SyncTests(unittest.TestCase):
    def setUp(self):
        def repo(files):
            tmp = tempfile.TemporaryDirectory()
            self.addCleanup(tmp.cleanup)
            return GitAPI(tmp.name, files)
        settings = b"""| Setting | Value |
|---|---|
| Schema | 1 |
| Activation | inactive |
| Direct memory publication | disabled |
| Unattended agent publication | disabled |
| Template proposals | disabled |
"""
        old = repo({"docs/TEMPLATE.md": b"old", "obsolete.txt": b"remove me"})
        tracked = sync.snapshot(sync.tree(old, old.sha)[1])
        self.local = repo({"user/configuration/SETTINGS.md": settings, sync.BASELINE: sync.manifest("v0.0.0", tracked),
                           "docs/TEMPLATE.md": b"old", "obsolete.txt": b"remove me",
                           "local.txt": b"keep",
                           "user/DEPLOYMENT.md": b"local evidence", "user/memory/private.md": b"private data",
                           "user/README.md": b"legacy private notes",
                           "user/configuration/DELEGATIONS.md": b"private delegations"})
        files = {"governance/CONSTITUTION.md": b"fixture",
                 "docs/TEMPLATE.md": b"new", "future/data.bin": b"\0\xff",
                 "user/memory/private.md": b"upstream", "user/future.txt": b"upstream",
                 "user/DEPLOYMENT.md": b"upstream", "user/configuration/SETTINGS.md": b"upstream",
                 ".github/CODEOWNERS": b"* @other", ".agents/skills/new/SKILL.md": b"new skill",
                 sync.BASELINE: b"ignored"}
        self.public = repo(files)

    def execute(self, publish=True):
        return sync.run(self.local, self.public, REPO, self.local.sha, publish)

    def test_independent_histories_and_review(self):
        self.assertTrue(self.execute(False))
        self.assertFalse(self.local.writes)
        self.assertTrue(self.execute())
        self.assertFalse(self.execute())
        self.assertEqual(len(self.local.prs), 1)
        for value in (b"private data", b"legacy private notes", b"private delegations"):
            self.assertNotIn(value, self.local.reads)
        self.assertNotIn(b"upstream", self.public.reads)
        self.assertNotIn(b"ignored", self.public.reads)
        proposed = sync.tree(self.local, self.local.branch)[1]
        original = sync.tree(self.local, self.local.sha)[1]
        for path in original:
            if not sync.managed(path) and path != sync.BASELINE:
                self.assertEqual(proposed[path], original[path])
        self.assertNotIn("user/future.txt", proposed)
        self.assertNotIn("obsolete.txt", proposed)
        self.assertEqual(proposed["local.txt"], original["local.txt"])
        self.assertEqual(sync.read(self.local, proposed, "future/data.bin"), b"\0\xff")
        self.assertIn(".agents/skills/new/SKILL.md", proposed)
        self.assertIn("governance/CONSTITUTION.md", proposed)
        self.assertFalse(self.public.writes)
        git = self.local.git
        self.assertEqual(git("show", self.local.branch + ":user/memory/private.md"), b"private data")
        git("read-tree", "HEAD")
        git("merge", "-q", "--no-ff", self.local.branch, "-m", "mock PR merge")
        script = Path(__file__).with_name("review.py")
        subprocess.run(["python3", "-I", "-B", script], cwd=self.local.folder, check=True)
        Path(self.local.folder, "unexpected").touch()
        git("add", "unexpected")
        git("commit", "--amend", "-qm", "extra path")
        self.assertNotEqual(subprocess.run(["python3", "-I", "-B", script], cwd=self.local.folder,
                                           capture_output=True).returncode, 0)

    def test_conflicts_deletions_repeat_and_downgrade(self):
        def files(sha):
            return {"file": ["100644", sha * 40]} if sha else {}
        old = sync.manifest(TAG, files("a"))
        for local, remote in [(None, "b"), ("c", "b"), ("c", None), ("c", "a")]:
            self.assertFalse(sync.plan(old, files(local), "v2.0.0", files(remote))[1])
        for tag in [TAG, "v0.9.0"]:
            self.assertFalse(sync.plan(old, files("a"), tag, files("b"))[1])
        self.assertFalse(sync.plan(old, {"new": files("a")["file"]}, "v2.0.0",
                                   {"new": files("b")["file"]})[1])

    def test_executable_mode_and_local_changes(self):
        old = {"tool": ["100644", "a" * 40], "custom": ["100644", "b" * 40]}
        current = dict(old, custom=["100644", "c" * 40])
        incoming = dict(old, tool=["100755", "a" * 40])
        _, changes = sync.plan(sync.manifest(TAG, old), current, "v2.0.0", incoming)
        self.assertEqual(set(changes), {"tool", sync.BASELINE})
        self.assertEqual(changes["tool"], incoming["tool"])

    def test_new_directory_cannot_replace_local_file(self):
        old = {"existing": ["100644", "a" * 40]}
        current = dict(old, new=["100644", "b" * 40])
        incoming = {**old, "new/file": ["100644", "c" * 40]}
        self.assertFalse(sync.plan(sync.manifest(TAG, old), current, "v2.0.0", incoming)[1])

    def test_next_release_discovers_new_files_without_manifest_edits(self):
        self.assertTrue(self.execute())
        self.local.sha = self.local.branch
        self.local.prs.clear()
        Path(self.public.folder, "future/new.txt").write_bytes(b"future")
        self.public.git("add", ".")
        self.public.git("commit", "-qm", "another new file")
        self.public.sha = self.public.git("rev-parse", "HEAD").decode().strip()
        with patch(__name__ + ".TAG", "v1.0.1"):
            self.assertTrue(self.execute())
            self.assertEqual(self.local.git("show", self.local.branch + ":future/new.txt"), b"future")
            self.local.sha = self.local.branch
            self.assertFalse(self.execute(False))

    def test_workflow_and_framework_share_one_proposal(self):
        workflow = Path(self.public.folder, ".github/workflows/new.yml")
        workflow.parent.mkdir(parents=True)
        workflow.write_text("name: new")
        self.public.git("add", ".")
        self.public.git("commit", "-qm", "add workflow")
        self.public.sha = self.public.git("rev-parse", "HEAD").decode().strip()
        self.assertTrue(self.execute(False))
        self.assertFalse(self.local.writes)
        self.assertTrue(self.execute())
        self.assertEqual(len(self.local.prs), 1)
        proposed = sync.tree(self.local, self.local.branch)[1]
        self.assertIn(".github/workflows/new.yml", proposed)
        self.assertIn("future/data.bin", proposed)

    def test_reject_unsafe_data(self):
        for path in ["user/memory/private.md", "USER/new", "../file", ".git/config",
                     ".github/CODEOWNERS", sync.BASELINE, "a\\b"]:
            raw = sync.manifest(TAG, {path: ["100644", "a" * 40]})
            with self.assertRaises(sync.Stop):
                sync.baseline(raw)
        for mode in ("120000", "160000"):
            with self.assertRaises(sync.Stop):
                sync.snapshot({"file": {"type": "blob", "mode": mode}})
        with self.assertRaises(sync.Stop):
            sync.API(sync.SOURCE, "private-token")
        with self.assertRaises(sync.Stop):
            sync.parse('{"release":1,"release":2}')

    def test_fail_closed(self):
        for key, value in (("private", False), ("change", True), ("inject", True)):
            with self.subTest(key=key), patch.object(self.local, key, value):
                with self.assertRaises(sync.Stop):
                    self.execute()
                self.assertIsNone(self.local.branch)

    def test_disabled(self):
        with patch.dict(os.environ, {}, clear=True):
            sync.main()

    def test_inactive_installation_through_cli(self):
        env = {"SYNC_ENABLED": "true", "GITHUB_REPOSITORY": REPO, "GH_TOKEN": "local",
               "GITHUB_EVENT_NAME": "schedule", "GITHUB_REF": "refs/heads/main",
               "DEFAULT_BRANCH": "main", "GITHUB_SHA": self.local.sha,
               "GITHUB_OUTPUT": str(Path(self.local.folder, "outputs"))}
        with patch.dict(os.environ, env, clear=True), patch.object(
            sync, "API", side_effect=[self.public, self.local, self.public, self.local]
        ):
            with patch.object(sync.sys, "argv", ["sync.py", "check"]):
                sync.main()
                self.assertEqual(Path(env["GITHUB_OUTPUT"]).read_text(), "available=true\n")
                self.assertFalse(self.local.writes)
            with patch.object(sync.sys, "argv", ["sync.py", "publish"]):
                for scope in ("", "other"):
                    os.environ["AGENTOS_TEMPLATE_SYNC_SCOPE"] = scope
                    with self.assertRaises(sync.Stop):
                        sync.main()
                self.assertFalse(self.local.writes)
                os.environ["AGENTOS_TEMPLATE_SYNC_SCOPE"] = "framework"
                sync.main()
        self.assertEqual(len(self.local.prs), 1)
        self.assertEqual(self.local.sha, self.local.git("rev-parse", "HEAD").decode().strip())
        self.assertFalse(any(b"Activation" in data for data in self.local.reads))
        self.assertNotIn(".github/CODEOWNERS", sync.tree(self.local, self.local.branch)[1])

    def test_invalid_baseline(self):
        with self.assertRaises(sync.Stop):
            sync.plan(b'{}', b'old', TAG, b'new')

    def test_lost_branch_acknowledgement(self):
        def lost(path="", body=None):
            response = self.local(path, body)
            if path == "/git/refs":
                raise TimeoutError()
            return response
        with self.assertRaises(TimeoutError):
            sync.run(lost, self.public, REPO, self.local.sha, True)
        self.assertTrue(self.local.branch)
        self.assertFalse(self.local.prs)
        self.assertEqual(self.local.writes.count("/git/refs"), 1)
