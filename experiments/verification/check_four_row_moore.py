"""Audit the two-ended bottom projection and the terminal quotients.

Run with Python 3.9+ after check_four_row_cyclic_bottom.py. This script
observes the actual truncations and uses a second terminal calculation.
"""

import json
from collections import Counter, defaultdict

from check_four_row_closures import divisors
from check_four_row_cyclic_bottom import (
    AUX,
    CERT,
    IDENTITY,
    MARK,
    PERMUTATIONS,
    advance,
    bounds,
    initial,
    models,
    require,
)


def quotient(cells, t, sigma, index):
    """Work on the *original* dual state, without horizontal operations."""

    marked = index == MARK
    ordinary = sigma == IDENTITY
    auxiliary = index == AUX and {sigma[1], sigma[2]} == {0, 3}

    def full(mask):
        a, b = divmod(mask, 16)
        return all(((a >> sigma[i]) | (b >> i)) & 1 for i in range(4))

    keep = {i for i, g in enumerate(cells) if full(g.used)}
    counts = Counter(cells[i].size for i in keep)
    ds = defaultdict(list)
    for k in sorted(counts):
        cols = [
            {j: x for j, x in cells[i].boundary.items() if j in keep}
            for i in sorted(keep)
            if cells[i].size == k
        ]
        ds[k] = divisors(cols)
    require(t % 3 == 0, "terminal residue")
    base = 4 + t // 3
    if marked:
        require(counts == {3: 64, 4: 48, 5: 2}, "terminal sizes")
        require(ds[5] == [1, 1], "first boundary")
        require(ds[4] == ([1] * 44 if ordinary else [1] * 45 + [3]), "second boundary")
    if index == AUX:
        require(counts == ({4: 1} if auxiliary else {}), "auxiliary sizes")
    groups = []
    for k in sorted(counts):
        offset = base - k
        free = counts[k] - len(ds[k]) - len(ds[k + 1])
        torsion = [d for d in ds[k] if d > 1]
        require(free >= 0 and (not free or 0 <= offset <= 2), "terminal support", k, t)
        require(
            torsion == ([3] if marked and not ordinary and offset == 0 else []),
            "torsion",
            k,
        )
        if offset == 0:
            require(
                free == (2 if marked and ordinary else int(auxiliary)), "terminal rank"
            )
        if marked and offset == 1:
            require(free == (20 if ordinary else 18), "next rank")
        if free or torsion:
            groups.append((offset, free, tuple(torsion)))
    result = tuple(sorted(groups))
    if marked:
        require(
            result
            == (((0, 2, ()), (1, 20, ())) if ordinary else ((0, 0, (3,)), (1, 18, ()))),
            "marked groups",
        )
    return result


def record_widths(group):
    """Combine any multiplicities of states at the current step."""
    out = Counter()
    for batch in zip(*group):
        rows = defaultdict(set)
        for profile in batch:
            for mask, heights in profile.items():
                rows[mask].update(heights)
        for mask, heights in rows.items():
            chosen = [a for a, b in heights if b]
            if not chosen:
                continue
            delta = max(chosen) - min(a for a, b in heights)
            require(delta in (0, 3, 6, 9), "cube width", mask, delta)
            out[delta // 3] += 1
    return out


def verify():
    raw = json.loads(CERT.read_text(encoding="utf-8"))
    states, weights = models(raw)
    groups = Counter(
        quotient(cells, t, sigma, i)
        for i, (cells, t) in enumerate(zip(states, weights))
        for sigma in PERMUTATIONS
    )
    require(
        groups
        == {
            (): 912,
            ((1, 1, ()),): 288,
            ((2, 1, ()),): 36,
            ((1, 2, ()),): 8,
            ((0, 1, ()),): 4,
            ((0, 2, ()), (1, 20, ())): 1,
            ((0, 0, (3,)), (1, 18, ())): 23,
        },
        "all terminal groups",
        groups,
    )
    print("All 1272 dual terminal quotients passed. State 36 has 44 unit factors")
    print("for the identity and 45 units and one 3 for every other permutation.")
    values = bounds(raw["bounds"])
    first = []
    initial(values, first)
    require(len(first) == 6, "initial steps")
    later = []
    for cells, t in zip(states, weights):
        stage = []
        advance(cells, t, values, 3, stage)
        require(len(stage) == 3, "period length")
        later.append(stage)
    counts = record_widths([first]) + record_widths(later)
    require(counts == {0: 132, 1: 407, 2: 450, 3: 51}, "width distribution", counts)
    print("All normalized cube widths", dict(sorted(counts.items())))


if __name__ == "__main__":
    verify()
