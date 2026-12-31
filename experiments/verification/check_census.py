"""Reproduce the planar matching homology census, using plantri 5.8.

Pass an existing plantri executable and build the two C++ programs first.
Every job checks the three stream counts (two for undecorated graphs).
Completed jobs can be reused with --resume. Default: a short sample.
"""

import argparse
import hashlib
import json
import re
import subprocess
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryFile

from check_planar import CERT, check_with_scan, decode, graph6, require
from plane_faces import homology

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "experiments" / "results" / "planar-census.json"
BUILD = ROOT / "tmp" / "plane"
FAMILIES = {
    "minimum2": ("-pc1m2g", 4, 11),
    "minimum3": ("-pc1m3g", 12, 12),
    "ears": ("-pc1m3g", 5, 11),
    "polyhedra": ("-pg", 12, 12),
    "cubic": ("-dg", 4, 15),
    "quartic": ("-gqd", 8, 24),
}
BATCHES = {
    ("minimum2", 11): 48,
    ("minimum3", 12): 48,
    ("ears", 9): 6,
    ("ears", 10): 18,
    ("ears", 11): 36,
    ("polyhedra", 12): 16,
    ("cubic", 14): 5,
    ("cubic", 15): 16,
    ("quartic", 23): 5,
    ("quartic", 24): 16,
}


@dataclass(frozen=True)
class Job:
    family: str
    size: int
    shard: int

    @property
    def name(self):
        return f"{self.family}-{self.size}-{self.shard}"

    @property
    def order(self):
        if self.family == "cubic":
            return 2 * self.size - 4
        if self.family == "quartic":
            return self.size - 2
        if self.family == "ears":
            return 12
        return self.size

    def command(self, program):
        flags, lo, hi = FAMILIES[self.family]
        count = BATCHES.get((self.family, self.size), 1)
        require(lo <= self.size <= hi and 0 <= self.shard < count, "invalid job")
        return [str(program), flags, str(self.size), f"{self.shard}/{count}"]


def jobs():
    for family, (_, lo, hi) in FAMILIES.items():
        for size in range(lo, hi + 1):
            for shard in range(BATCHES.get((family, size), 1)):
                yield Job(family, size, shard)


def selected(job, suite):
    if suite == "quick":
        return job.size <= {"minimum2": 8, "ears": 6, "quartic": 17, "cubic": 11}.get(
            job.family, 0
        )
    if suite == "minimal":
        return job.family in ("minimum2", "minimum3", "ears")
    return suite == "all" or job.family == suite


def decode6(code):
    n = ord(code[0]) - 63
    pairs = ((i, j) for j in range(n) for i in range(j))
    edges = [
        e
        for pos, e in enumerate(pairs)
        if (ord(code[1 + pos // 6]) - 63) & (32 >> (pos % 6))
    ]
    require(graph6(n, set(edges)) == code, "graph6 round trip")
    return n, edges


def reference_ears(codes):
    """A second implementation for the small cores, including the empty case."""
    for code in codes:
        m, edges = decode6(code)
        for chosen in combinations(edges, 12 - m):
            out = set(edges)
            for t, endpoints in enumerate(chosen, m):
                out.update((i, t) for i in endpoints)
            yield graph6(12, out)


def check_decorations(plantri, ears):
    for n in (4, 5, 6, 7):
        codes = subprocess.check_output([plantri, "-pc1m3g", str(n)], text=True)
        run = subprocess.run(
            [ears, "12"], text=True, input=codes, capture_output=True, check=True
        )
        require(
            run.stdout.splitlines() == list(reference_ears(codes.splitlines())),
            "decoration mismatch",
            n,
        )
    print("Decorations agree with Python for all cores through order seven.")


def record(codes):
    out = {}
    for line in codes:
        code, ds = decode(line)
        free, torsion = homology(ds)
        require(code not in out, "duplicate residual graph in shard")
        out[code] = {
            "ranks": {str(k - 1): v for k, v in sorted(free.items())},
            "torsion": {str(k - 1): list(v) for k, v in sorted(torsion.items())},
        }
    return out


def verify_records(table, scan):
    expected = {}
    for item in table.values():
        for code, groups in item["residual"].items():
            expected[code] = (
                {int(k) + 1: v for k, v in groups["ranks"].items()},
                {int(k) + 1: tuple(v) for k, v in groups["torsion"].items()},
            )
    for mode in ("greedy", "forward", "backward"):
        check_with_scan(str(scan), mode, expected)
    anchors = json.loads(CERT.read_text(encoding="utf-8"))
    for name in ("I", "D", "Q2", "Q3"):
        require(anchors[name]["graph6"] in expected, "missing anchor", name)
    print("Checked every recorded residual graph in three vertex orders.")


def totals(log, pattern):
    log.seek(0)
    text = log.read().decode("utf-8").strip()
    match = re.fullmatch(pattern, text.splitlines()[-1])
    require(match, "program output", text)
    return tuple(map(int, match.groups()))


def run(job, plantri, ears, scan):
    cmd = job.command(plantri)
    # There is no 3-connected simple quadrangulation on nine vertices.
    # The scanner requires nonempty input, so check this generator stream alone.
    if job.family == "quartic" and job.size == 9:
        proc = subprocess.run(cmd, capture_output=True, check=True)
        require(not proc.stdout and b"0 quartic graphs" in proc.stderr, "empty case")
        return {"generated": 0, "tested": 0, "residual": {}}
    with (
        TemporaryFile() as genlog,
        TemporaryFile() as decolog,
        TemporaryFile() as checklog,
    ):
        with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=genlog) as gen:
            feed = gen.stdout
            deco = None
            if job.family == "ears":
                deco = subprocess.Popen(
                    [ears, "12"], stdin=feed, stdout=subprocess.PIPE, stderr=decolog
                )
                feed.close()
                feed = deco.stdout
            check = subprocess.run(
                [scan, "census", str(job.order)],
                stdin=feed,
                stdout=subprocess.PIPE,
                stderr=checklog,
                text=True,
            )
            feed.close()
            if deco is not None:
                require(deco.wait() == 0, "decoration failed", job.name)
            require(gen.wait() == 0, "generation failed", job.name)
        (generated,) = totals(genlog, r"(\d+) .+ written to stdout;.*")
        sent = generated
        if deco is not None:
            n, sent = totals(decolog, r"(\d+) cores, (\d+) decorations")
            require(n == generated, "core count", job.name)
        tested, unresolved = totals(
            checklog, r"(\d+) graphs, (\d+) residual differentials"
        )
        rows = check.stdout.splitlines()
        require(sent == tested and len(rows) == unresolved, "counts", job.name)
        require(check.returncode == int(bool(unresolved)), "scan failed", job.name)
        return {"generated": generated, "tested": tested, "residual": record(rows)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plantri", type=Path)
    parser.add_argument(
        "--suite", choices=["all", "minimal", "quick", *FAMILIES], default="quick"
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="reuse verified shards for identical binaries",
    )
    parser.add_argument("--checkpoint", type=Path, default=BUILD / "census")
    args = parser.parse_args()
    expected = json.loads(RESULTS.read_text(encoding="utf-8"))
    require(set(expected) == {j.name for j in jobs()}, "coverage")
    programs = (args.plantri.resolve(), BUILD / "add_ears", BUILD / "scan")
    fingerprint = [
        hashlib.sha256(p.read_bytes()).hexdigest() for p in (*programs, Path(__file__))
    ]
    verify_records(expected, programs[2])
    check_decorations(*programs[:2])
    args.checkpoint.mkdir(parents=True, exist_ok=True)
    total = 0
    hits = 0
    for job in jobs():
        if not selected(job, args.suite):
            continue
        path = args.checkpoint / (job.name + ".json")
        info = None
        if args.resume and path.is_file():
            saved = json.loads(path.read_text(encoding="utf-8"))
            if saved.get("fingerprint") == fingerprint:
                info = saved["result"]
        if info is None:
            info = run(job, *programs)
        require(info == expected[job.name], "mismatch", job.name, info)
        temporary = path.with_suffix(".new")
        temporary.write_text(
            json.dumps({"fingerprint": fingerprint, "result": info}) + "\n",
            encoding="utf-8",
        )
        temporary.replace(path)
        total += info["tested"]
        hits += sum(bool(v["torsion"]) for v in info["residual"].values())
        print(
            job.name,
            info["tested"],
            "inputs",
            len(info["residual"]),
            "residual",
            flush=True,
        )
    print(args.suite, total, "inputs counting repetitions", hits, "with torsion")


if __name__ == "__main__":
    main()
