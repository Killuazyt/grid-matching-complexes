"""Proof by exact linear representations for the three infinite rows of (7).

Run python3 check.py from this directory. Uses only the standard library.
The cases C_0, J_7, J_3, D, E and G are separate finite computations.
"""
from blocks import Audit
from horizontal import check_retraction, horizontal
from states import homotopy, models
from vertical import cones, extend, vertical


def proof(family, r):
    if family == "C":
        # k>=1, N=k+1.
        a = Audit(f"C, k = {r} mod 3, k>=1", 2, 3, (r+1) % 3)
    else:
        # N=p+2, p=floor((2k+1)/3). No need to impose a parity on p.
        a = Audit(f"{family}, k = {r} mod 3", 2+int(r != 0))
    X, Z, full = models(family, r)
    for W, name in ((X, "input"), (Z, "horizontal"), (full, "principal")):
        a.complex(W, name)
    a.eq(full.on(Z.degree) @ full.d @ Z.on(), Z.d, "horizontal restriction")
    a.eq(full.d @ Z.on(), Z.d, "horizontal inclusion")
    Y, J, Q, K = horizontal(a, family, r, X, Z)
    W, B, M, inv = vertical(a, family, r, Z, full)
    T = cones(Y)
    a.complex(T, "raw target")
    F = extend(J, T, W) @ M
    G = inv @ extend(Q, W, T)
    L = extend(K, T, T, -1)
    check_retraction(a, T, B, F, G, L, "full")
    # Verify the width and top labels used for the realization of this row.
    a.eq(B.on(), B.on(q=1)+B.on(q=2)+B.on(q=3), "range")
    a.eq(B.on(q=3), B.on(q=3, exact=7), "top labels")
    a.eq(B.on(q=1), full.on(q=1), "bottom")
    a.eq(B.d @ full.on(), full.d, "principal inclusion")
    h = homotopy(family, (r+1) % 3, full, 7)
    a.eq(B.d @ h @ B.on(q=1), B.on(q=1), "fill the bottom")
    print("verified", a.name)
    return a


if __name__ == "__main__":
    for state in "ABC":
        for residue in range(3):
            proof(state, residue)
    print("All nine parameter classes passed by exact finite-word identities.")
