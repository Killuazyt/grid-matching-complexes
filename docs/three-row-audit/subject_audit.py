"""Test whether SCOPE subject-line record identifiers still occur in file paths."""

import argparse
import re
import subprocess
from pathlib import Path

REV = "213b68b61c092f4355816dd0f2f5120641e70332"
ID = re.compile(r"--([0-9a-f]{12})(?![0-9a-f])")
TITLE = re.compile(
    r"grid|three.row|3.times.n|3-x-n|graph-strip|cartesian|2609\.27366|c4be8d96c6fd",
    re.IGNORECASE,
)
TOPIC = re.compile(
    r"matching|independence|homolog|homotop|2609\.27366|c4be8d96c6fd", re.IGNORECASE
)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True)


def audit(repo, history, show):
    if git(history, "rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("A full commit history is required")
    subjects = git(history, "log", "--format=%s", REV)
    paths = git(repo, "ls-tree", "-r", "--name-only", REV)
    tokens = set(ID.findall(subjects))
    present = set(ID.findall(paths))
    simple = set(re.findall(r"--([0-9a-f]{12})/", paths))
    linked = set()
    with_result = set()
    for p in paths.splitlines():
        if p.endswith(("/RESULT.md", "/FAILED_ATTEMPT.md")):
            with_result.update(ID.findall(p))
            if p.startswith("failed-attempts/") and "/withdrawn-" in p:
                linked.update(ID.findall(p))
    print("commits", git(history, "rev-list", "--count", REV).strip())
    print("tokens in subjects", len(tokens))
    print("tokens in paths", len(present))
    print("subject tokens absent with directory-end rule", len(tokens - simple))
    print("of these in withdrawn records", len((tokens - simple) & linked))
    print("subject tokens absent with full rule", len(tokens - present))
    print(
        "subject tokens absent on result and failed attempt paths",
        len(tokens - with_result),
    )
    picked = sorted(
        {s for s in subjects.splitlines() if TITLE.search(s) and TOPIC.search(s)}
    )
    print("distinct selected subjects", len(picked))
    if show:
        print(*picked, sep="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scope", type=Path)
    parser.add_argument("--subjects", action="store_true")
    parser.add_argument(
        "--history",
        type=Path,
        help="optional separate full clone of the same commit history",
    )
    args = parser.parse_args()
    audit(args.scope, args.history or args.scope, args.subjects)
