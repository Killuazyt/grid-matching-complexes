"""Check labelled Hurewicz conditions and all final pair dimensions through n=20.

This imports the ordinary integral certificate verifier. The geometric cuts
are different because two one-step decompositions are deliberately withheld.
Run from the repository root with Python 3.9+ and the standard library.
"""

from collections import Counter
import csv
from functools import lru_cache

from check_four_row_pairs import Pairings, ROOT, require, verify_certificate
from check_four_row_top_spheres import degree_ranks


def verify():
    states, transitions = verify_certificate()
    pairing = Pairings(states)
    used = set()

    @lru_cache(None)
    def expand(i, length):
        """Algebraic expansion only, including any steps withheld on spaces."""
        blocks = Counter({(0, i): 1})
        for _ in range(length):
            new = Counter()
            for (s, j), v in blocks.items():
                for t, u in transitions[j]:
                    require(t >= 0, "negative shift", j, t, u)
                    new[s + t, u] += v
            blocks = new
        return blocks

    @lru_cache(None)
    def low(i, mask):
        return min(degree_ranks(states[i], mask), default=None)

    def check_step(i, length):
        """Test every source cell against the sublevel of the whole target."""
        if (i, length) in used:
            return
        blocks = expand(i, length)
        for mask in range(16):
            sizes = [s + g.size for s, j in blocks for g in states[j] if g.used == mask]
            if sizes:
                for s, j in blocks:
                    b = low(j, mask)
                    require(
                        b is None or b + s >= max(sizes) - 1,
                        "Hurewicz range",
                        i,
                        length,
                        mask,
                        j,
                        s,
                        b,
                        max(sizes),
                    )
        used.add((i, length))

    @lru_cache(None)
    def cut(i, length):
        # (shift, state, extra) represents T^extra C_state [shift].
        if length == 0:
            return Counter({(0, i, 0): 1})
        if length == 1 and i in (31, 97):
            return Counter({(0, i, 1): 1})
        step = 2 if i == 31 else 1
        check_step(i, step)
        out = Counter()
        for (s, j), v in expand(i, step).items():
            for (t, u, extra), w in cut(j, length - step).items():
                out[s + t, u, extra] += v * w
        return out

    reference = {n: Counter() for n in range(1, 21)}
    with (ROOT / "results" / "four-row-pair-ranks.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            reference[int(row["n"])][int(row["dimension"])] = int(row["rank"])

    exceptions = []
    for n in range(1, 21):
        left, right = cut(0, n // 2), cut(0, (n + 1) // 2)
        total, widths = Counter(), Counter()
        for (s, i, e), a in left.items():
            for (t, j, f), b in right.items():
                local = pairing.combine(expand(i, e), expand(j, f))
                if not local:
                    continue
                width = max(local) - min(local)
                widths[width] += a * b
                if width > 1:
                    exceptions.append(
                        (n, i, e, j, f, a * b, {k + s + t: v for k, v in local.items()})
                    )
                for k, v in local.items():
                    total[k + s + t] += a * b * v
        require(total == reference[n], "rank table disagreement", n)
        print(n, widths[0], widths[1], sum(widths.values()) - widths[0] - widths[1])
    require(
        exceptions == [(19, 97, 0, 97, 1, 1, {24: 2, 25: 4336, 26: 496})],
        "unexpected wide pair",
        exceptions,
    )
    require(Counter(h for i, h in used) == {1: 118, 2: 1}, "geometric step counts")
    require(len(pairing.computed) == 10585, "integral pair count")
    print("OK. Geometric step counts by length", dict(Counter(h for i, h in used)))
    print("Unique wide pair", exceptions[0])
    print("Distinct integral pair checks", len(pairing.computed))


if __name__ == "__main__":
    verify()
