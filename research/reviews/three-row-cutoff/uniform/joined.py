"""Inspect (u,v) on degree zero, and the induced relation-complex differentials."""

from states_check import *
from exact import det, rowids


def lattice(X, Y, q, mask):
    raw = which(X, q, mask)
    out = which(Y, q, mask)
    A = [[X[x][t].get(y, 0) for t in (3, 4) for x in raw] for y in out]
    ds, V = diag(A, 2 * len(raw), True)
    assert all(d == 1 for d in ds)
    R = [row[len(ds) :] for row in V]
    return raw, R, 2 * len(raw) - len(ds), len(out) - len(ds)


def table(F, i, mask):
    X = state(F, i, 0)
    Y = state(F, i, 1)
    lattices = [lattice(X, Y, q, mask) for q in range(4)]
    rk = [z[2] for z in lattices]
    co = [z[3] for z in lattices]
    # Incoming R-boundaries in all original C0^2 coordinates. A primitive
    # image here is primitive inside the subgroup R as well.
    clear = []
    for q in range(3):
        prev = lattices[q][0]
        raw, R, r, _ = lattices[q + 1]
        A = [
            [
                sum(
                    X[x][2].get(y, 0) * R[j + half * len(raw)][k]
                    for j, x in enumerate(raw)
                )
                for k in range(r)
            ]
            for half in range(2)
            for y in prev
        ]
        ds = diag(A, r)[0]
        assert all(z == 1 for z in ds)
        clear.append(len(ds))
    beta = [rk[q] - clear[q] + co[q + 1] for q in range(3)]
    return rk[:3], co[:3], clear, beta


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    for F, i in product("ABC", range(3)):
        print(F, i + int(F == "C"))
        for mask in range(8):
            r, c, kill, beta = table(F, i, mask)
            print(" ", mask, *("".join(map(str, a)) for a in (r, c, kill, beta)))
            if F == "C" and i == 0:
                continue
            assert max(beta) <= (1 if F == "C" else 2)
