"""One-way framework updates. No private input selects an upstream URL or destination path."""
import base64
import hashlib
import json
import os
import re
import sys
import urllib.request
from urllib.parse import quote

SOURCE = "MindfulSkepticOrg/AgentOS"
BASELINE = ".github/template-sync/manifest.json"
SETTINGS = "user/configuration/SETTINGS.md"
PREFIX = "agentos-template/"
LIMIT = 2 * 1024 * 1024
GOVERNING = ("HUMAN_MANDATES.md", "CONSTITUTION.md", "PROJECTS.md", "SOFTWARE.md")


class Stop(Exception):
    pass


def require(condition):
    if not condition:
        raise Stop()


def object_pairs(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs))
    return result


def parse(raw):
    return json.loads(raw, object_pairs_hook=object_pairs)


def oid(value):
    require(re.fullmatch(r'[0-9a-f]{40}(?:[0-9a-f]{24})?', value))
    return value


def version(tag):
    require(re.fullmatch(r'v(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}', tag))
    return tuple(map(int, tag[1:].split('.')))


def managed(path):
    # The installation owns its whole user tree and GitHub review policy.
    name = path.casefold()
    return (name.split("/")[0] != "user" and name != BASELINE.casefold()
            and name != ".github/codeowners")


def validate_path(path):
    require(path and "\\" not in path and all(c.isprintable() for c in path))
    for part in path.split("/"):
        require(part == part.rstrip(" .") and part.casefold() not in ("", ".git"))
    require(not path.casefold().startswith((".github/codeowners/", BASELINE.casefold() + "/")))
    require(managed(path))


def snapshot(entries):
    files = {}
    for path, item in entries.items():
        if item["type"] == "tree" or not managed(path):
            continue
        validate_path(path)
        require(item["type"] == "blob" and item["mode"] in ("100644", "100755"))
        files[path] = [item["mode"], oid(item["sha"])]
    return files


def manifest(tag, files):
    version(tag)
    return (json.dumps({"release": tag, "files": files}, sort_keys=True, indent=2) + "\n").encode()


def baseline(raw):
    data = parse(raw)
    require(set(data) == {"release", "files"} and isinstance(data["files"], dict))
    tag, files = data["release"], data["files"]
    if isinstance(files.get("docs/TEMPLATE.md"), str):
        print("Guide-only baseline detected. Complete the one-time migration in docs/SYNC.md.")
        raise Stop()
    require(files and raw == manifest(tag, files))
    for path, (mode, sha) in files.items():
        validate_path(path)
        require(mode in ("100644", "100755"))
        oid(sha)
    return tag, files


def blob_id(data, length):
    raw = b"blob %d\0" % len(data) + data
    return hashlib.new("sha1" if length == 40 else "sha256", raw).hexdigest()


def plan(previous, current, tag, incoming):
    old_tag, old = baseline(previous)
    if version(tag) <= version(old_tag):
        return "No newer release", {}
    changes = {}
    for path in sorted(old.keys() | incoming.keys()):
        before, now, new = old.get(path), current.get(path), incoming.get(path)
        if before == new or now == new:
            continue
        if now != before:
            return "Local customization conflicts with release: " + path, {}
        changes[path] = new
    # Reject file/directory collisions with retained local paths before uploading blobs.
    target = (current.keys() - changes.keys()) | {p for p, value in changes.items() if value}
    for path in target:
        parts = path.split("/")
        if any("/".join(parts[:i]) in target for i in range(1, len(parts))):
            return "File and directory conflict: " + path, {}
    if old == incoming:
        return "No framework change", {}
    # Advance the baseline even if a change was already applied manually.
    require(incoming)
    hash_length = len(next(iter(old.values()))[1])
    changes[BASELINE] = ["100644", blob_id(manifest(tag, incoming), hash_length)]
    return "Framework update available", changes


def git_entries(ref):
    import subprocess
    raw = subprocess.check_output(["git", "ls-tree", "-rz", ref])
    entries = {}
    for row in raw.split(b"\0")[:-1]:
        meta, path = row.split(b"\t", 1)
        mode, kind, sha = meta.decode().split()
        entries[path.decode()] = dict(mode=mode, type=kind, sha=sha)
    return entries


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise Stop()


class API:
    def __init__(self, repo, token=None, *, upstream_token=None):
        require(re.fullmatch(r'[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+', repo))
        self.upstream = repo.lower() == SOURCE.lower()
        if self.upstream:
            require(token is None)
            token = upstream_token
        else:
            require(token and upstream_token is None)
        self.root = "https://api.github.com/repos/" + repo
        self.headers = {"Accept": "application/vnd.github+json", "User-Agent": "AgentOS-sync"}
        if token:
            self.headers["Authorization"] = "Bearer " + token

    def __call__(self, path="", body=None):
        require(body is None or not self.upstream)
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(self.root + path, data=data,
                                     headers={**self.headers, "Content-Type": "application/json"})
        with urllib.request.build_opener(NoRedirect).open(req, timeout=20) as reply:
            raw = reply.read(4_000_001)
            require(len(raw) <= 4_000_000)
            return parse(raw)


def tree(api, commit):
    info = api("/git/commits/" + oid(commit))
    require(info["sha"] == commit)
    root = oid(info["tree"]["sha"])
    obj = api("/git/trees/" + root + "?recursive=1")
    require(obj["sha"] == root and obj["truncated"] is False)
    entries = {e["path"]: e for e in obj["tree"]}
    require(len(entries) == len(obj["tree"]))
    return root, entries


def read(api, entries, path):
    item = entries.get(path)
    if item is None:
        return None
    require(item["mode"] == "100644" or (managed(path) and item["mode"] == "100755"))
    require(item["type"] == "blob" and item["size"] <= LIMIT)
    sha = oid(item["sha"])
    blob = api("/git/blobs/" + sha)
    require(blob["encoding"] == "base64" and blob["sha"] == sha)
    data = base64.b64decode(blob["content"].replace("\n", ""), validate=True)
    require(len(data) == item["size"])
    require(blob_id(data, len(sha)) == sha)
    return data


def release(public):
    info = public("/releases/latest")
    require(info["draft"] is False and info["prerelease"] is False)
    tag = info["tag_name"]
    version(tag)
    ref = public("/git/ref/tags/" + tag)["object"]
    if ref["type"] == "tag":
        ref = public("/git/tags/" + oid(ref["sha"]))["object"]
    require(ref["type"] == "commit")
    return tag, oid(ref["sha"])


def authorize(public, private, local, pin, branch):
    _, policy = tree(public, pin)
    for name in GOVERNING:
        data = read(public, policy, "governance/" + name)
        require(data and data.strip())
        if name == "HUMAN_MANDATES.md":
            require(b"Template only" not in data and b"[Mandate" not in data
                    and re.search(rb"(?m)^- [^\s\[]", data))
    schemas = parse(read(public, policy, "governance/compatibility.json"))["supported_configuration_schemas"]
    require(isinstance(schemas, list) and all(type(n) is int for n in schemas) and 1 in schemas)
    settings = read(private, local, SETTINGS).decode()
    rows = [line.split("|") for line in settings.splitlines() if line.startswith("|")]
    require(all(len(row) == 4 for row in rows))
    values = object_pairs([(row[1].strip(), row[2].strip()) for row in rows])
    require(values == {"Setting": "Value", "---": "---", "Schema": "1", "Activation": "active",
                       "Direct memory publication": "disabled", "Unattended agent publication": "disabled",
                       "Template proposals": "enabled"})
    owners = read(private, local, ".github/CODEOWNERS").decode().strip()
    require(re.fullmatch(r"\* @[A-Za-z0-9-]+", owners) and not owners.lower().endswith("-bot"))
    rules = private("/rules/branches/" + quote(branch, safe=''))
    require(any(r["type"] == "pull_request" and
                r["parameters"].get("required_approving_review_count", 0) >= 1 and
                r["parameters"].get("require_code_owner_review") and
                r["parameters"].get("dismiss_stale_reviews_on_push") for r in rules))


def leaves(entries):
    return {p: [v["mode"], v["sha"]] for p, v in entries.items() if v["type"] != "tree"}


def validate_tree(before, after, changes):
    expected = leaves(before)
    for path, value in changes.items():
        require(path == BASELINE or managed(path))
        if value is None:
            del expected[path]
        else:
            expected[path] = value
    require(leaves(after) == expected)


def create_items(private, public, local, remote, changes, state):
    items = []
    for path, value in changes.items():
        if value is None:
            items.append(dict(path=path, type="blob", mode=local[path]["mode"], sha=None))
            continue
        mode, sha = value
        data = state if path == BASELINE else read(public, remote, path)
        require(len(data) <= LIMIT)
        result = private("/git/blobs", {"encoding": "base64",
                                        "content": base64.b64encode(data).decode()})
        uploaded = oid(result["sha"])
        require(uploaded == sha)
        items.append(dict(path=path, type="blob", mode=mode, sha=uploaded))
    return items


def run(private, public, repo, base, publish=False, pin=None, workflow_writer=None, approved=None):
    branch = private()["default_branch"]
    def guard():
        meta = private()
        require(meta["private"] is True and meta["full_name"] == repo and
                meta["default_branch"] == branch and not branch.startswith(PREFIX))
        require(private("/git/ref/heads/" + quote(branch, safe='/'))["object"]["sha"] == base)

    guard()
    root, local = tree(private, base)
    tag, source = release(public)
    _, remote = tree(public, source)
    print("Latest release", tag, source)
    incoming = snapshot(remote)
    previous = read(private, local, BASELINE)
    message, changes = plan(previous, snapshot(local), tag, incoming)
    print(message)
    for path, value in changes.items():
        print("Delete" if value is None else "Update" if path in local else "Add", path)
    workflows = any(p.casefold().startswith(".github/workflows/") for p in changes)
    if workflows:
        print("Workflow changes require approval of this exact source commit and a workflow writer.")
    if changes:
        require(len(manifest(tag, incoming)) <= LIMIT)
        require(all(remote[p]["size"] <= LIMIT for p, value in changes.items()
                    if value and p != BASELINE))
    if not changes or not publish:
        return bool(changes)
    if workflows:
        require(approved == source and workflow_writer is not None)
        private = workflow_writer
        guard()
    authorize(public, private, local, oid(pin), branch)
    name = PREFIX + tag
    existing = private("/pulls?state=open&per_page=100")
    require(len(existing) < 100)
    if any(p["head"]["ref"].startswith(PREFIX) for p in existing):
        print("Pending template PR. Review it first.")
        return False
    if private("/pulls?state=all&head=" + quote(repo.split('/')[0] + ':' + name)):
        print("Release already proposed.")
        return False

    guard()
    state = manifest(tag, incoming)
    items = create_items(private, public, local, remote, changes, state)
    new_tree = oid(private("/git/trees", {"base_tree": root, "tree": items})["sha"])
    guard()
    commit = oid(private("/git/commits", {"message": "Update framework to " + tag,
                                         "tree": new_tree, "parents": [base]})["sha"])
    # Inspect the actual outgoing tree before exposing a branch or PR.
    actual, proposed = tree(private, commit)
    require(actual == new_tree)
    validate_tree(local, proposed, changes)
    require(read(private, proposed, BASELINE) == state)
    require(release(public) == (tag, source))
    authorize(public, private, local, pin, branch)
    guard()
    private("/git/refs", {"ref": "refs/heads/" + name, "sha": commit})
    guard()
    require(private("/git/ref/heads/" + name)["object"]["sha"] == commit)
    pr = private("/pulls", {"title": "Review framework " + tag, "base": branch, "head": name,
                            "body": "Source commit: " + source + "\n\nReview every change against the release. "
                            "Merging does not change the installed governance pin."})
    require(pr["head"]["sha"] == commit and pr["base"]["sha"] == base)
    print("Created private review PR", int(pr["number"]))
    return True


def main():
    env = os.environ
    if env.get("SYNC_ENABLED") != "true":
        return
    repo = env["GITHUB_REPOSITORY"]
    require(env["GITHUB_EVENT_NAME"] in ("schedule", "workflow_dispatch"))
    require(env["GITHUB_REF"] == "refs/heads/" + env["DEFAULT_BRANCH"])
    require(sys.argv[1:] in (["check"], ["publish"]))
    publish = sys.argv[1] == "publish"
    upstream = API(SOURCE, upstream_token=env.get("AGENTOS_UPSTREAM_TOKEN"))
    writer = env.get("AGENTOS_WORKFLOW_WRITER")
    result = run(API(repo, env["GH_TOKEN"]), upstream, repo, oid(env["GITHUB_SHA"]),
                 publish, env.get("SYNC_PIN"), API(repo, writer) if publish and writer else None,
                 env.get("APPROVED_WORKFLOW_SOURCE"))
    if not publish and result:
        with open(env["GITHUB_OUTPUT"], "a") as stream:
            stream.write("available=true\n")


if __name__ == "__main__":
    try:
        if sys.argv[1:2] == ["baseline"]:
            sys.stdout.buffer.write(manifest(sys.argv[2], snapshot(git_entries("HEAD"))))
        else:
            main()
    except Exception:
        sys.exit("Sync stopped. Check source, permissions, policy, branch state and existing proposals privately.")
