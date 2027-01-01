"""Find and verify short deletion trees using signed Euler bounds only for pruning.
No matchings, homology ranks, or preexisting deletion trees are loaded.
"""

from graph_checks import edges, poly
from functools import lru_cache
import json


def make(n, width=6):
    E = edges(n)
    closed = [sum(1 << k for k, f in enumerate(E) if set(e) & set(f)) for e in E]
    root = (1 << len(E)) - 1

    def indices(S):
        while S:
            bit = S & -S
            yield bit.bit_length() - 1
            S ^= bit

    @lru_cache(None)
    def chi(S):
        if not S:
            return 1
        j = (S & -S).bit_length() - 1
        return chi(S ^ (1 << j)) - chi(S & ~closed[j])

    @lru_cache(None)
    def best(S):
        if not S:
            return 1, None
        if any(not (S & (closed[j] ^ (1 << j))) for j in indices(S)):
            return 0, None
        low = (S & -S).bit_length() - 1
        target = abs(chi(S))
        value, chosen = 10**15, None
        left_mask = (1 << (low + width)) - 1
        right_mask = -1 << max(0, S.bit_length() - width)
        for i in indices(S & (left_mask | right_mask)):
            D, L = S ^ (1 << i), S & ~closed[i]
            if abs(chi(D)) + abs(chi(L)) >= value:
                continue
            c = best(L)[0]
            if abs(chi(D)) + c >= value:
                continue
            c += best(D)[0]
            if c < value:
                value, chosen = c, i
            if value == target:
                break
        return value, chosen

    proof = {}

    def emit(S):
        value, i = best(S)
        if i is None or S in proof:
            return
        proof[S] = i
        emit(S ^ (1 << i))
        emit(S & ~closed[i])

    result = best(root)
    emit(root)
    print(
        "columns",
        n,
        "width",
        width,
        "total cells",
        result[0],
        "distinct splits",
        len(proof),
        "states",
        best.cache_info().currsize,
        "Euler",
        chi.cache_info().currsize,
        flush=True,
    )
    return proof


def replay(n, proof):
    # Plain edge-set recurrence. Neither the Euler bound nor search is needed here.
    E = edges(n)
    visited = set()

    @lru_cache(None)
    def U(S):
        if not S:
            return (1,)
        if any(all(e == f or not set(e) & set(f) for f in S) for e in S):
            return ()
        mask = sum(1 << i for i, e in enumerate(E) if e in S)
        visited.add(mask)
        i = proof[mask]
        e = E[i]
        assert e in S
        deletion = S - {e}
        link = frozenset(f for f in S if not set(e) & set(f))
        return poly(U(deletion), (0,) + U(link))

    out = U(frozenset(E))
    assert visited == set(proof)
    return out


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    expected = (1, 2, 5, 9, 16, 31, 55, 94, 163, 273)
    for n, a in enumerate(expected, 1):
        proof = make(n)
        out = replay(n, proof)
        assert out == (0,) * n + ((a, 2) if n == 10 else (a,))
        print("independent edge-set replay", n, out, flush=True)
    # Check that the supplied compressed witness uses exactly the computed choices.
    import pathlib

    path = pathlib.Path(__file__).with_name("ten_choices.json")
    supplied = {int(k): v for k, v in json.loads(path.read_text()).items()}
    assert replay(10, supplied) == out
    assert supplied == proof
