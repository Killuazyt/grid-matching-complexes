"""Run the public WRS paper-index queries or replay them from the same local cache."""

import bisect
import hashlib
import itertools
import json
import os
import pathlib
import re
import subprocess
import sys
import time

if len(sys.argv) != 2:
    raise SystemExit("usage: python3 query.py CACHE_DIRECTORY")
cache = pathlib.Path(sys.argv[1])
cache.mkdir(exist_ok=True, parents=True)
os.chdir(cache)

BASE = "https://worldresearchstate.com/research/"
CLAUSES = [
    "matching complex",
    "matching complexes",
    "matchings complex",
    "matchings complexes",
    "independence complex",
    "independence complexes",
    "matching shukla",
    "matching chauhan",
    "grid simplicial",
    "grid homology",
    "grids homology",
    "grid wedge",
    "grids wedge",
    "grid shukla",
    "grids shukla",
    "jonsson matchings",
    "jonsson matching",
    "chessboard homology",
    "lefschetz grid",
    "lefschetz grids",
    "chessboard complexes",
    "matching grid complex",
    "matching grids complex",
    "matching grid complexes",
    "matching grids complexes",
    "matching grid homotopy",
    "matching grids homotopy",
    "matching homology",
    "matching simplicial",
    "matching sphere grid",
    "matching lefschetz",
    "matching torsion",
    "matching 2609",
    "27366v1",
    "27366v2",
    "09915v1",
    "09915v2",
    "shukla",
    "chauhan",
    "27366",
    "09915",
    "10496",
]
TERMS = sorted(set(" ".join(CLAUSES).split()))


def get(name):
    p = pathlib.Path(name if name == "index.json" else name.removeprefix("text/"))
    if not p.exists():
        p.parent.mkdir(exist_ok=True, parents=True)
        time.sleep(0.42)
        subprocess.run(
            [
                "curl",
                "--compressed",
                "--fail",
                "--silent",
                "--show-error",
                "--retry",
                "2",
                "--max-time",
                "40",
                BASE + name,
                "-o",
                str(p) + ".temp",
            ],
            check=True,
        )
        pathlib.Path(str(p) + ".temp").replace(p)
    files[name] = hashlib.sha256(p.read_bytes()).hexdigest()
    return json.loads(p.read_bytes())


def shard(t):
    w = 2166136261
    for c in t.encode("ascii"):
        w = ((w ^ c) * 16777619) & 0xFFFFFFFF
    return w % 512


files = {}
data = get("index.json")
dg = get("text/docs.json")
guide = get("text/guide.json")
print(
    "works",
    len(data),
    "versions",
    sum(len(p["versions"]) for p in data),
    "documents",
    len(dg["docs"]),
    "pages",
    guide["pages"],
    flush=True,
)
ids = {p[3] for p in dg["docs"]}
print("unindexed", sorted(v[1] for p in data for v in p["versions"] if v[1] not in ids))
keys = [p[0] for p in dg["docs"]]
pos = {}
for t in TERMS:
    if t in dg["common"]:
        print("ignored as common", t)
        continue
    r = shard(t)
    pos[t] = set(itertools.accumulate(get(f"text/i/{r}.json").get(t, [])))
    print(t, r, len(pos[t]), flush=True)
hits = {}
for clause in CLAUSES:
    if any(t not in pos for t in clause.split()):
        continue
    pages = set.intersection(*(pos[t] for t in clause.split()))
    for pg in sorted(pages):
        lo, path, name, idv = dg["docs"][bisect.bisect_right(keys, pg) - 1]
        a = hits.setdefault(idv, [name, {}, path])
        a[1].setdefault(clause, []).append(pg - lo + 1)
    print(clause, len(pages))
for p in data:
    if re.search(
        "matchings? (?:and |or )?complex|independence complex|chessboard complex|three.row grid|3.(?:times|×).?n grid|homology of (?:a )?grid|2609[.]27366|2106[.]09915|10[.]37236/10496|line graph complexes|Morse complexes|three\\s*by\\s*n grid",
        str(p),
        re.IGNORECASE,
    ):
        print("metadata", p["id"], p["title"])
print("candidate versions", len(hits))
short = []
for i, (name, h, path) in sorted(hits.items()):
    if (
        any(
            (
                "matching" in t
                and (
                    "grid" in t
                    or "homology" in t
                    or "lefschetz" in t
                    or "torsion" in t
                    or "simplicial" in t
                    or "2609" in t
                )
            )
            or "shukla" in t
            or "chauhan" in t
            or "grid homology" in t
            or "grids homology" in t
            or "chessboard" in t
            or "jonsson" in t
            or t[:1].isdigit()
            for t in h
        )
        or len(h) >= 3
    ):
        short.append(i)
        print(i, name, ",".join(h))
print("focused versions", len(short))
pathlib.Path("focused.tsv").write_text(
    "".join(i + "\t" + ",".join(sorted(hits[i][1])) + "\n" for i in short)
)
pathlib.Path("hits.json").write_text(json.dumps(hits, indent=1, sort_keys=True))
pathlib.Path("inputs.sha256").write_text(
    "".join(h + "  " + p + "\n" for p, h in sorted(files.items()))
)
