"""Compare the formula with independently constructed fixed and quotient boundaries."""

import argparse
from collections import Counter

from character import genpaths, ordinary, spheres
from direct import homology
from morse import morse


def predicted(n, g, paths):
    rows = spheres(n, g, paths)
    D = ordinary(n, paths)
    F = Counter()
    plus = Counter()
    minus = Counter()
    tors = Counter()
    for (d, f), r in rows.items():
        F[f] += r
        (plus if (d - f) % 2 == 0 else minus)[d] += r
        for i in range(f + 2, d, 2):
            tors[i] += r
    free = Counter()
    for d in D:
        extra = D[d] - plus[d] - minus[d]
        assert extra >= 0 and extra % 2 == 0
        total = extra // 2 + plus[d]
        if total:
            free[d] = total
    for i in range(max(D) + 6):
        assert tors[i] == sum(
            F[i - 2 - 2 * h] - plus[i - 2 * h] - minus[i - 1 - 2 * h]
            for h in range(i + 1)
        )
    return {(k): v for k, v in F.items() if v}, (
        dict(free),
        {i: (2,) * u for i, u in tors.items() if u},
    )


def verify(first=2, last=10, rawOrbit=5, rawFixed=10, skipOrbit=False):
    paths = genpaths(last)
    for n in range(first, last + 1):
        for g in "rkh":
            F, Q = predicted(n, g, paths)
            answer = morse(n, g, "fixed")[1:]
            assert answer == (F, {}), (n, g, answer, F)
            if n <= rawFixed:
                assert homology(n, g, "fixed")[1:] == answer
            if not skipOrbit:
                answer = morse(n, g, "orbit")[1:]
                assert answer == Q, (n, g, answer, Q)
                if n <= rawOrbit:
                    assert homology(n, g, "orbit")[1:] == answer
        print("verified all actions", n, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    a = argparse.ArgumentParser()
    a.add_argument("--first", type=int, default=2)
    a.add_argument("--last", type=int, default=10)
    a.add_argument("--rawOrbit", type=int, default=5)
    a.add_argument("--rawFixed", type=int, default=10)
    a.add_argument("--fixedOnly", action="store_true")
    args = a.parse_args()
    verify(args.first, args.last, args.rawOrbit, args.rawFixed, args.fixedOnly)
