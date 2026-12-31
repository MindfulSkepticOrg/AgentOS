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
                    os.environ, dict(env, AGENTOS_UPSTREAM_TOKEN=secret), clear=True
                ), patch.object(sync.sys, "argv", ["sync.py", mode]), patch.object(
                    sync, "run", return_value=False
                ) as run:
                    sync.main()
                    local, upstream = run.call_args.args[:2]
                    self.assertEqual(local.headers["Authorization"], "Bearer local")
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
        self.protected = True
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
        if path.startswith("/rules/branches/"):
            return [dict(type="pull_request", parameters=dict(required_approving_review_count=1,
                         require_code_owner_review=True, dismiss_stale_reviews_on_push=True))] if self.protected else []
        if path.startswith("/pulls?"):
            return self.prs
        if path == "/git/trees":
            self.git("read-tree", body["base_tree"])
            for item in body["tree"]:
                sha = self.git("hash-object", "-w", "--stdin", data=item["content"].encode()).strip()
                self.git("update-index", "--cacheinfo", item["mode"], sha, item["path"])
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
| Activation | active |
| Direct memory publication | disabled |
| Unattended agent publication | disabled |
| Template proposals | enabled |
"""
        self.local = repo({sync.SETTINGS: settings, sync.BASELINE: sync.manifest("v0.0.0", b"old"),
                           sync.GUIDE: b"old", ".github/CODEOWNERS": b"* @owner",
                           "user/memory/private.md": b"private data"})
        files = {"governance/" + name: b"- synthetic fixture" for name in sync.GOVERNING}
        files.update({sync.GUIDE: b"new", "governance/compatibility.json": b'{"supported_configuration_schemas":[1]}',
                      "user/memory/private.md": b"upstream", "extra.md": b"surprise",
                      ".github/workflows/new.yml": b"untrusted"})
        self.public = repo(files)

    def execute(self, publish=True):
        return sync.run(self.local, self.public, REPO, self.local.sha, publish, self.public.sha)

    def test_independent_histories_and_review(self):
        self.assertTrue(self.execute(False))
        self.assertFalse(self.local.writes)
        self.assertTrue(self.execute())
        self.assertFalse(self.execute())
        self.assertEqual(len(self.local.prs), 1)
        self.assertNotIn(b"private data", self.local.reads)
        self.assertNotIn(b"surprise", self.public.reads)
        self.assertFalse(self.public.writes)
        git = self.local.git
        self.assertEqual(git("show", self.local.branch + ":user/memory/private.md"), b"private data")
        git("read-tree", "HEAD")
        git("merge", "-q", "--no-ff", self.local.branch, "-m", "mock PR merge")
        script = Path(__file__).with_name("review.py")
        subprocess.run(["python3", "-I", script], cwd=self.local.folder, check=True)
        Path(self.local.folder, "unexpected").touch()
        git("add", "unexpected")
        git("commit", "--amend", "-qm", "extra path")
        self.assertNotEqual(subprocess.run(["python3", "-I", script], cwd=self.local.folder,
                                           capture_output=True).returncode, 0)

    def test_conflicts_deletions_repeat_and_downgrade(self):
        old = sync.manifest(TAG, b"old")
        for local, remote in [(None, b"x"), (b"mine", b"x"), (b"old", None),
                              (b"mine", b"old"), (b"new", b"new")]:
            self.assertFalse(sync.plan(old, local, "v2.0.0", remote)[1])
        for tag in [TAG, "v0.9.0"]:
            self.assertFalse(sync.plan(old, b"old", tag, b"new")[1])

    def test_reject_unsafe_data(self):
        for path in ["user/memory/private.md", "../file", ".github/workflows/test.yml"]:
            raw = sync.manifest(TAG, b"x").replace(sync.GUIDE.encode(), path.encode())
            with self.assertRaises(sync.Stop):
                sync.plan(raw, b"x", "v2.0.0", b"new")
        for mode in ("120000", "160000", "100755"):
            with self.assertRaises(sync.Stop):
                sync.read(None, {"file": {"mode": mode}}, "file")
        with self.assertRaises(sync.Stop):
            sync.API(sync.SOURCE, "private-token")
        with self.assertRaises(sync.Stop):
            sync.parse('{"release":1,"release":2}')

    def test_fail_closed(self):
        for key, value in (("protected", False), ("private", False), ("change", True), ("inject", True)):
            with self.subTest(key=key), patch.object(self.local, key, value):
                with self.assertRaises(sync.Stop):
                    self.execute()
                self.assertIsNone(self.local.branch)

    def test_disabled(self):
        with patch.dict(os.environ, {}, clear=True):
            sync.main()

    def test_incompatible_or_unapproved_pin(self):
        for content in (b'{"supported_configuration_schemas":[2]}', b"Template only"):
            original = sync.read
            def invalid(api, entries, path):
                if path.endswith("compatibility.json" if content.startswith(b"{") else "HUMAN_MANDATES.md"):
                    return content
                return original(api, entries, path)
            with patch.object(sync, "read", invalid), self.assertRaises(sync.Stop):
                self.execute()
            self.assertFalse(self.local.writes)

    def test_revocation_and_invalid_baseline(self):
        old = sync.read
        def revoked(api, entries, path):
            data = old(api, entries, path)
            return data.replace(b"enabled", b"disabled") if path == sync.SETTINGS else data
        with patch.object(sync, "read", revoked), self.assertRaises(sync.Stop):
            self.execute()
        self.assertFalse(self.local.writes)
        with self.assertRaises(sync.Stop):
            sync.plan(b'{}', b'old', TAG, b'new')

    def test_lost_branch_acknowledgement(self):
        def lost(path="", body=None):
            response = self.local(path, body)
            if path == "/git/refs":
                raise TimeoutError()
            return response
        with self.assertRaises(TimeoutError):
            sync.run(lost, self.public, REPO, self.local.sha, True, self.public.sha)
        self.assertTrue(self.local.branch)
        self.assertFalse(self.local.prs)
        self.assertEqual(self.local.writes.count("/git/refs"), 1)
