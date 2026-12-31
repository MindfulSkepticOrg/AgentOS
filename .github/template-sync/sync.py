"""One-way guide updates. No private input selects an upstream URL or destination path."""
import base64
import hashlib
import json
import os
import re
import sys
import urllib.request
from urllib.parse import quote

SOURCE = "MindfulSkepticOrg/AgentOS"
GUIDE = "docs/TEMPLATE.md"
BASELINE = ".github/template-sync/manifest.json"
SETTINGS = "user/configuration/SETTINGS.md"
PREFIX = "agentos-template/"
LIMIT = 128 * 1024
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


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest(tag, content):
    version(tag)
    return (json.dumps({"release": tag, "files": {GUIDE: digest(content)}},
                       indent=2) + "\n").encode()


def plan(previous, current, tag, incoming):
    # Never copy a remote manifest. Even local metadata cannot grant new paths.
    require(previous)
    old = parse(previous)
    require(set(old) == {"release", "files"} and set(old["files"]) == {GUIDE})
    baseline = old["files"][GUIDE]
    require(previous == (json.dumps({"release": old["release"], "files": {GUIDE: baseline}}, indent=2) + "\n").encode())
    require(re.fullmatch('[0-9a-f]{64}', baseline))
    if version(tag) <= version(old["release"]):
        return "No newer release", {}
    if incoming is None or current is None:
        return "Deletion requires manual review", {}
    require(0 < len(incoming) <= LIMIT and b'\x00' not in incoming)
    incoming.decode("utf-8")
    if current == incoming or digest(incoming) == baseline:
        return "No guide change", {}
    if digest(current) != baseline:
        return "Local customization preserved", {}
    return "Guide update available", {GUIDE: incoming, BASELINE: manifest(tag, incoming)}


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
    require(item["mode"] == "100644" and item["type"] == "blob" and item["size"] <= LIMIT)
    sha = oid(item["sha"])
    blob = api("/git/blobs/" + sha)
    require(blob["encoding"] == "base64" and blob["sha"] == sha)
    data = base64.b64decode(blob["content"].replace("\n", ""), validate=True)
    require(len(data) == item["size"])
    raw = b"blob %d\0" % len(data) + data
    require(hashlib.new("sha1" if len(sha) == 40 else "sha256", raw).hexdigest() == sha)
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


def validate_tree(before, after, changes, private):
    require(set(changes) == {GUIDE, BASELINE})
    def leaves(entries):
        return {p: (v["mode"], v["sha"]) for p, v in entries.items() if v["type"] != "tree"}
    a, b = leaves(before), leaves(after)
    require(a.keys() == b.keys() and {p for p in a if a[p] != b[p]} == set(changes))
    for path, expected in changes.items():
        require(read(private, after, path) == expected)


def run(private, public, repo, base, publish=False, pin=None):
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
    print("Latest release", tag, source, "— review framework and updater changes separately.")
    message, changes = plan(read(private, local, BASELINE), read(private, local, GUIDE),
                            tag, read(public, remote, GUIDE))
    print(message)
    if not changes or not publish:
        return bool(changes)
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
    items = [{"path": path, "type": "blob", "mode": "100644", "content": data.decode()}
             for path, data in changes.items()]
    new_tree = oid(private("/git/trees", {"base_tree": root, "tree": items})["sha"])
    guard()
    commit = oid(private("/git/commits", {"message": "Update template guide to " + tag,
                                         "tree": new_tree, "parents": [base]})["sha"])
    # Inspect the actual outgoing tree before exposing a branch or PR.
    actual, proposed = tree(private, commit)
    require(actual == new_tree)
    validate_tree(local, proposed, changes, private)
    require(release(public) == (tag, source))
    authorize(public, private, local, pin, branch)
    guard()
    private("/git/refs", {"ref": "refs/heads/" + name, "sha": commit})
    guard()
    require(private("/git/ref/heads/" + name)["object"]["sha"] == commit)
    pr = private("/pulls", {"title": "Review template guide " + tag, "base": branch, "head": name,
                            "body": "Source commit: " + source + "\n\nReview both the guide and its "
                            "baseline. Governance, skills and updater upgrades require separate review."})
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
    result = run(API(repo, env["GH_TOKEN"]), upstream, repo, oid(env["GITHUB_SHA"]),
                 publish, env.get("SYNC_PIN"))
    if not publish and result:
        with open(env["GITHUB_OUTPUT"], "a") as stream:
            stream.write("available=true\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        sys.exit("Sync stopped. Check source, permissions, policy, branch state and existing proposals privately.")
