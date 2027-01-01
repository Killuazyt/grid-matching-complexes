"""Filter the second-stage WRS texts locally and print matched counts."""

import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import unicodedata

if len(sys.argv) != 2:
    raise SystemExit("usage: python3 inspect_hits.py CACHE_DIRECTORY")
os.chdir(sys.argv[1])
hits = json.loads(pathlib.Path("hits.json").read_text())
patts = {
    "css": r"27366|2609\s*[.]\s*27366|2609\.?\s*2736|shukla|chauhan",
    "gss": r"09915|10496|10\.37236/10496",
    "phrase": r"(?:matching|chessboard|independence)\s+complex(?:es)?\b",
    "strip": r"(?:three.?row|3\s*(?:by|x|×)\s*(?:n|m|k)|three\s*by|[23].?row|matching.{1,50}grid|grid.{1,50}matching)",
    "equivariant": r"(?:lefschetz|involution|equivariant|half.turn|orbit space).{0,130}(?:matching|grid)|(?:matching|grid).{0,130}(?:lefschetz|involution|equivariant|half.turn|orbit space)",
}
out = pathlib.Path("texts")
out.mkdir(exist_ok=True)
with open("selected.tsv", "w") as fp:
    print("version", "sha256", *patts, sep="\t", file=fp)
    for line in pathlib.Path("focused.tsv").read_text().splitlines():
        i = line.split("\t")[0]
        title, cs, path = hits[i]
        if not re.fullmatch(r"/research/papers/WRS-P[0-9]+/v/\d+/", path):
            raise ValueError(path)
        if not re.fullmatch(r"WRS-P[0-9]+-v[0-9]+", i):
            raise ValueError(i)
        p = out / (i + ".txt")
        if not p.exists():
            time.sleep(0.85)
            r = subprocess.run(
                [
                    "curl",
                    "-fsSL",
                    "--compressed",
                    "--retry",
                    "2",
                    "--max-time",
                    "40",
                    "https://worldresearchstate.com" + path + "text.txt",
                    "-o",
                    str(p) + ".temp",
                ],
                check=False,
            )
            if r.returncode:
                print("unavailable", i, flush=True)
                continue
            pathlib.Path(str(p) + ".temp").replace(p)
        data = p.read_bytes()
        s = " ".join(unicodedata.normalize("NFKC", data.decode()).lower().split())
        if "append each" not in s or i.lower() not in s:
            raise ValueError(i)
        vals = [len(re.findall(pat, s)) for pat in patts.values()]
        print(i, hashlib.sha256(data).hexdigest(), *vals, sep="\t", file=fp, flush=True)
        if any(vals):
            print(i, vals, title, flush=True)
