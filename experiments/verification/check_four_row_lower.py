"""Verify integral transfer on the bottom line for lengths divisible by three.

Run from the repository root using Python 3.9+.
See research/proofs/four-row-lower.md for the truncation and rank formula.
"""

import json
from collections import Counter
from math import comb as binomial
from pathlib import Path

import check_four_row_bottom as bottom
from check_four_row_even_second import extend
from check_four_row_pairs import (
    Cell,
    check,
    copy,
    direct_sum,
    eliminate,
    ranks,
    require,
    sparse,
    verify_map,
)

ROOT = Path(__file__).resolve().parents[1] / "certificates"


def change_basis(A, u, v, m):
    """Replace the basis vector u by u+m v and transform the differential."""
    require(
        A[u].used == A[v].used and A[u].size == A[v].size and u != v, "basis change"
    )
    for i, x in A[v].boundary.items():
        d = A[u].boundary
        d[i] = d.get(i, 0) + m * x
        if d[i] == 0:
            del d[i]
    for g in A:
        r = g.boundary
        if u in r:
            r[v] = r.get(v, 0) - m * r[u]
            if r[v] == 0:
                del r[v]


def euclidean(A, mask, *, ordered=False):
    """Cancel equal-label units and, if needed, expose more by basis changes."""
    for _ in range(500):
        A = eliminate(A, mask, ordered=ordered)
        inc = [
            (abs(x), x, g.used, i, j)
            for j, g in enumerate(A)
            for i, x in g.boundary.items()
            if g.used == A[i].used
        ]
        if not inc:
            return A
        _, x, L, i, j = min(inc)
        for _, y, M, k, t in inc:
            if M != L or (k, t) == (i, j):
                continue
            if k == i:
                change_basis(A, t, j, -((y + x // 2) // x))
                break
            if t == j:
                change_basis(A, i, k, (y + x // 2) // x)
                break
        else:
            raise ArithmeticError("isolated nonunit")
    raise ArithmeticError("non-convergence")


def read_model(weight):
    raw = json.loads(
        (ROOT / f"four-row-lower{-weight}.json").read_text(encoding="utf-8")
    )
    states = []
    for key in raw["states"]:
        cells = []
        for d, mask, entries in key:
            require(
                type(d) is int and d >= 0 and type(mask) is int and 0 <= mask < 16,
                "invalid basis",
            )
            cells.append(Cell(d, mask, sparse(entries, len(key))))
        check(cells)
        states.append(cells)
    weights = raw["weights"]
    transitions = raw["transitions"]
    require(len(states) == len(weights) == len(transitions), "list sizes")
    require(raw["states"][0] == [[0, 15, []]] and weights[0] == weight, "initial state")
    require(all(type(t) is int for t in weights), "weights")
    return states, weights, transitions


def verify_step(a, states, weights, t, record):
    blocks, columns, rows = record
    b = direct_sum(states, blocks)
    n = len(a)
    require(n == len(b) == len(columns) == len(rows), "sizes")
    forward = [sparse(col, n) for col in columns]
    reverse = [{} for _ in range(n)]
    for j, row in enumerate(rows):
        for k, v in sparse(row, n).items():
            reverse[k][j] = v
    verify_map(b, a, forward, reverse)
    verify_map(a, b, reverse, forward)
    require(all(weights[j] == t + 3 * r for r, j in blocks), "target shifts")
    return Counter(j for _, j in blocks)


def graph(weight):
    """Use the bottom checker with a different choice of equal-label reduction."""
    states, weights, records = read_model(weight)
    edges = []
    outputs = []
    old = bottom.contract
    try:
        bottom.contract = euclidean
        for cells, t, record in zip(states, weights, records):
            end = euclidean(copy(cells), 0)
            h = ranks(end, 0)
            outputs.append(sum(v for k, v in h.items() if -3 * (k + 1) == t))
            a = bottom.trim(extend(cells), t - 4)
            edges.append(verify_step(a, states, weights, t - 4, record))
    finally:
        bottom.contract = old
    return edges, outputs, max(map(len, states))


def verify(weight=0):
    edges, outputs, largest = graph(weight)
    require((len(edges), largest) == (188, 162), "unexpected graph")
    degree = 7
    transient = 13
    num = [1, 2, 40, -44, -67, 248, -316, 215, -86, 16, 0, -1]
    nonzero = [33, 28, 21, 18, 13, 7, 7, 1, 1, 1, 1, 1, 1, 0]
    powers = [outputs]
    cutoff = transient + 3 * degree
    for _ in range(cutoff):
        powers.append(bottom.apply(edges, powers[-1]))

    def difference(n, i):
        return sum(
            (-1) ** j * binomial(degree, j) * powers[n - 3 * j][i]
            for j in range(min(degree, n // 3) + 1)
        )

    counts = [
        sum(bool(difference(n, i)) for i in range(len(edges)))
        for n in range(3 * degree, cutoff + 1)
    ]
    require(counts == nonzero and counts[-1] == 0, "matrix identity")
    expect = {3 * q: x for q, x in enumerate(num)}
    require(
        all(difference(n, 0) == expect.get(n, 0) for n in range(cutoff)), "numerator"
    )
    require(sum(num) == 8 and 3 * (len(num) - 1) < cutoff, "reduced denominator")
    print("OK.", len(edges), "states, maximum", largest, "cells per state.")
    print("Nonzero counts for the difference columns", counts)
    print("Numerator", num)


if __name__ == "__main__":
    verify()
