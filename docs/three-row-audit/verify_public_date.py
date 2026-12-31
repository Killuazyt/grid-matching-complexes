"""Check two archived public events and the precise Git content they identify.

Python 3.9+, Git and two hourly GH Archive downloads. Read only. The local
Git repository must contain the relevant history. A partial clone may
fetch missing trees or blobs while resolving the paths. No source file
from the archive is imported or executed.
"""
import argparse
import gzip
import hashlib
import json
import subprocess
from pathlib import Path


SIGN = "2026/10/11/half-turn-lefschetz-characters-and-full-symmetry-quotients-of-3--e4fab66f9a1a/"
SERIES = "2026/10/11/orthogonal-reflection-lefschetz-formulas-for-3-times-n-grid-matc--c1da8c8f4653/"
TEN = "2026/10/18/degree-ten-mod-two-homology-at-the-first-uncomputed-three-row-gr--c4be8d96c6fd/"
REPLAY = "213b68b61c092f4355816dd0f2f5120641e70332"
EARLY = "e7970a86eb52a25c6e66d1138bd9c53e740fadc0"
LATE = "f1e9bc437de5ae0bdb446ffca08fdf91d76280d7"


def expect(actual, expected):
    if actual != expected:
        raise ValueError(f"{actual!r} differs from expected {expected!r}")


def event(directory, hour, digest, line_number, event_id, date, push, head):
    path = directory / (hour+".json.gz")
    expect(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
    with gzip.open(path, "rb") as f:
        line = next(row for i, row in enumerate(f, 1) if i == line_number)
    e = json.loads(line)
    expect((e["type"], e["public"], e["repo"]["name"], e["repo"]["id"]),
           ("PushEvent", True, "SCOPE-Science/SCOPE2026", 1358814819))
    expect((e["id"], e["created_at"]), (event_id, date))
    p = e["payload"]
    expect((p["ref"], p["push_id"], p["head"]), ("refs/heads/main", push, head))
    print(date, "public PushEvent", event_id, "main", head)
    return p["before"]


def read_git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def check_file(repo, path, expected, *commits):
    for commit in commits:
        sha = read_git(repo, "rev-parse", "--verify", commit+":"+path).decode().strip()
        expect(sha, expected)
    print(expected, path)


def check(archive, repo):
    a = event(archive, "2026-10-12-22",
              "de7cd9b46bc3c5015e7f8ef39289d7226ee89e401ad32f3571592fb8b3be34de",
              48261, "23817257665", "2026-10-12T22:35:03Z", 46280682081, EARLY)
    b = event(archive, "2026-10-25-20",
              "104fbe255ce7849cff9574d039af088823b7e7f43ef86b95d2b48fbdcb39603c",
              34109, "25160710143", "2026-10-25T20:24:45Z", 47748554475, LATE)
    original = "253fe0b6c5a086d6c72f69a24b1f3d5efc5270be"
    for before, head in ((a, EARLY), (b, LATE), (EARLY, original),
                         (original, LATE), (LATE, REPLAY)):
        read_git(repo, "merge-base", "--is-ancestor", before, head)
    check_file(repo, SIGN+"RESULT.md", "a4cb481d25796304355be29e7a2598dd33b63fd7",
               EARLY, REPLAY)
    check_file(repo, SIGN+"verify.py", "f20214d2e172b5cd6c5766f1adf3fc10193375b0",
               EARLY, REPLAY)
    check_file(repo, SERIES+"RESULT.md", "d199b00691c31b4d49a1737070bf25b1f55abafb",
               EARLY, REPLAY)
    check_file(repo, TEN+"RESULT.md", "9aad2bcbc6054d24b0be571a38664fb3af2096a4",
               original, LATE, REPLAY)
    check_file(repo, TEN.rstrip("/"), "bb893c22780206d08adb93cd69729c11039c8054",
               LATE, REPLAY)
    for order, digest in (
        ("ascending", "82663163495ffa968da35680e19ba31f35a279c4e786506ad2b0dc0556d2369b"),
        ("descending", "3db9c6720dc73ef182e15c0a7f622bf1658700b83f53a028afcf62a1b3eada48"),
    ):
        data = read_git(repo, "cat-file", "blob",
                        LATE+":"+TEN+"certificates/"+order+"_mod2.txt")
        expect(hashlib.sha256(data).hexdigest(), digest)
        print(order, digest)
    print("Verified both public records and both matrix digests.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path, help="directory with the two .json.gz files")
    ap.add_argument("repo", type=Path, help="SCOPE2026 clone with commit history")
    args = ap.parse_args()
    check(args.archive, args.repo)
