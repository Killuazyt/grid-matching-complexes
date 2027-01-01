"""Check the integral quotient via subdivision and elimination before comparison."""

import sys
from pathlib import Path

from direct import homology
from morse import morse

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "paper" / "symmetry"))
from calculate import calculate


def check(n, g, mode):
    data = morse(n, g, mode)
    if n <= 6:
        assert data[1:] == homology(n, g, mode)[1:]
    _, ranks, torsion = data
    x = calculate(n, dict(k="C", r="R", h="H")[g])
    if mode == "orbit":
        want = {q - 1: d for q, (d, _) in x.quotient.items() if d}
        factors = {q - 1: (2,) * t for q, (_, t) in x.quotient.items() if t}
    else:
        want = {q - 1: v for q, v in x.fixed.items()}
        factors = {}
    assert (ranks, torsion) == (want, factors), (
        n,
        g,
        mode,
        ranks,
        torsion,
        want,
        factors,
    )
    print(n, g, mode, ranks, {k: len(t) for k, t in torsion.items()}, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    for mode, limit in (("fixed", 14), ("orbit", 10)):
        for n in range(1, limit + 1):
            for g in "rkh":
                check(n, g, mode)
