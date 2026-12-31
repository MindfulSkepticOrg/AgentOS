"""Run with the base revision's sync.py in the same trusted directory."""
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync


def state(ref):
    return subprocess.check_output(["git", "show", ref + ":" + sync.BASELINE])


before = sync.git_entries("HEAD^1")
after = sync.git_entries("HEAD")
tag, incoming = sync.baseline(state("HEAD"))
_, changes = sync.plan(state("HEAD^1"), sync.snapshot(before), tag, incoming)
sync.require(changes)
sync.validate_tree(before, after, changes)
