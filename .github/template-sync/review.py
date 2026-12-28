"""Read-only, base-side review of a proposed merge. Never import proposed code."""
import hashlib
import json
import re
import subprocess


def git(*args):
    return subprocess.check_output(["git", *args])


def require(ok):
    if not ok:
        raise SystemExit("Template PR requires manual investigation.")


guide = "docs/TEMPLATE.md"
state = ".github/template-sync/manifest.json"
paths = set(git("diff", "--no-renames", "--name-only", "-z", "HEAD^1", "HEAD").split(b"\0"))
require(paths == {guide.encode(), state.encode(), b""})


def inspect(ref):
    for path in (guide, state):
        require(git("ls-tree", ref, "--", path).startswith(b"100644 blob "))
    raw = git("show", ref + ":" + state)
    data = json.loads(raw)
    tag = data["release"]
    require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag))
    content = git("show", ref + ":" + guide)
    require(0 < len(content) <= 128 * 1024)
    expected = {"release": tag, "files": {guide: hashlib.sha256(content).hexdigest()}}
    require(raw == (json.dumps(expected, indent=2) + "\n").encode())
    return tuple(map(int, tag[1:].split(".")))


require(inspect("HEAD") > inspect("HEAD^1"))
