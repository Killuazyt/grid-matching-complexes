"""Labelled horizontal comparison, uniformly in the family index."""
from blocks import Blocks, Cells, diagonal
from states import homotopy, representatives
from words import FIRST, ID, LAST, ONES, ZERO


def horizontal(audit, family, r, X, Z):
    D = {}
    hh = {}
    I = {}
    Q = {}
    old = {}
    for H in range(8):
        U = 7-H
        z = Z.on(exact=H)
        old[H] = P = X.on(sub=U)
        D[H] = d = P @ X.d @ P
        h = hh[H] = homotopy(family, r, X, U)
        i, b = representatives(family, r, X, Z, H)
        I[H] = i
        deg = bin(H).count("1")
        audit.graded(h, X, X, 1, ("h", H), False)
        audit.graded(i, X, Z, -deg, ("i", H), False)
        audit.graded(b, Z, X, deg, ("left inverse", H), False)
        audit.eq(z @ Z.d @ z, Blocks(), "strict", H)
        audit.eq(d @ i, Blocks(), "cycles", H)
        audit.eq(b @ i, z, "bi", H)
        audit.eq(h @ i, Blocks(), "hi", H)
        audit.eq(h @ h, Blocks(), "hh", H)
        audit.eq(d @ h @ d, d, "dhd", H)
        audit.eq(h @ d @ h, h, "hdh", H)
        e = P - d @ h - h @ d
        q = Q[H] = b @ e
        audit.eq(i @ q, e, "iq", H)
        audit.eq(q @ i, z, "qi", H)
        audit.eq(q @ d, Blocks(), "qd", H)
        audit.eq(q @ h, Blocks(), "qh", H)

    # For the full old mask H=0 the horizontal homology basis is Z(0).
    a = ID - LAST
    expected = a + (FIRST if r == 2 else ZERO)
    if family == "C":
        expected = ZERO
    audit.eq(Z.on(exact=0), Z.on(exact=0, q=1), "terminal degree")
    audit.zero(Z.on(exact=0).size() - ONES @ expected @ ONES, "terminal rank")

    # Lift every representative down the proper horizontal submasks.
    # Recompute the chain condition on the resulting full map.
    parity = diagonal({i: ((-1)**X.degree[i])*ID for i in X.degree})
    lifted = {}
    for H in reversed(range(8)):
        rest = Blocks()
        for bit in (1, 2, 4):
            if not H & bit:
                sign = (-1)**bin(H & (bit-1)).count("1")
                rest += sign*(parity @ lifted[H | bit])
        F = lifted[H] = I[H] - hh[H] @ rest
        audit.eq(old[H] @ F, F, "live", H)
        audit.eq(F @ Z.on(exact=H), I[H], "leading", H)
        audit.graded(F, X, Z, -bin(H).count("1"), ("lift", H), False)
        for j in range(8):
            if H & ~j:
                audit.eq(F @ Z.on(exact=j), Blocks(), "mask", H, j)
        audit.eq(D[H] @ F + rest, F @ Z.d, "chain map", H)
    # Assemble every horizontal copy and its maps over the integer bases.
    Y = Cells()
    h, inc, proj, fall, F = Blocks(), Blocks(), Blocks(), Blocks(), Blocks()
    for H in range(8):
        for (i, _), live in old[H].items():
            Y.add((H, i), X.degree[i]+bin(H).count("1"), {H: live})
        Y.d += D[H].prefix(H, H)
        h += hh[H].prefix(H, H)
        inc += I[H].prefix(H)
        F += lifted[H].prefix(H)
        proj += Q[H].prefix(right=H)
        for bit in (1, 2, 4):
            if H & bit:
                sign = (-1)**bin(H & (bit-1)).count("1")
                fall += sign*(parity @ old[H]).prefix(H-bit, H)
    Y.d += fall
    audit.complex(Y, "horizontal columns")
    # The inverse of 1 + h*fall is a geometric sum of four terms.
    P = Y.on()
    for _ in range(3):
        P = Y.on() - (h @ fall) @ P
    L = P @ h
    G = proj - proj @ fall @ L
    audit.eq(P @ inc, F, "geometric sum lift")
    check_retraction(audit, Y, Z, F, G, L, "horizontal")
    return Y, F, G, L


def check_retraction(a, large, small, F, G, L, tag):
    a.graded(F, large, small, 0, (tag, "section"))
    a.graded(G, small, large, 0, (tag, "projection"))
    a.graded(L, large, large, 1, (tag, "homotopy"))
    a.eq(large.d @ F, F @ small.d, tag, "dF")
    a.eq(small.d @ G, G @ large.d, tag, "dG")
    a.eq(G @ F, small.on(), tag, "GF")
    a.eq(F @ G + large.d @ L + L @ large.d, large.on(), tag, "FG+dL+Ld")
    a.eq(L @ F, Blocks(), tag, "LF")
    a.eq(G @ L, Blocks(), tag, "GL")
    a.eq(L @ L, Blocks(), tag, "LL")
