"""An explicit triangular basis change for both new vertical edges."""
from blocks import Blocks
from words import ID, LOWER, ONES, ZERO, S


def cones(Z):
    W = Z.cut()
    for V in (3, 6):
        for i, labels in Z.mask.items():
            W.add((V, i), Z.degree[i]+1, {m | V: w for m, w in labels.items() if not (m & V)})
            W.d.put(i, (V, i), ID)
        W.d -= Z.d.prefix(V, V)
    W.d = W.on() @ W.d @ W.on()
    return W


def basis(family, Z, full, W):
    """Give images from the claimed decomposition to W. Record signed pivots."""
    B = full.cut()
    M = Z.on()
    P = Z.on()

    def add(i, j, w, pivot=False):
        M.put(i, j, w)
        if pivot:
            P.put(i, j, w)

    if family == "A":
        for V, tag in ((3, "mu"), (6, "nu")):
            add((V, "v"), tag, ID, True)
            y = ("y", V)
            B.add(y, 2, {V: B.mask["v"][0] - B.mask[tag][V]})
            add((V, "v"), y, ID, True)
        add((3, "v"), ("y", 3), -(B.mask["mu"][3] @ ONES))
        add("a", ("y", 3), LOWER)
        add("g", ("y", 6), -ID)
    if family == "B":
        for V, tag, e in ((3, "R", "g"), (6, "L", "a")):
            add((V, "v"), tag, ID, True)
            add((V, e), "r"+tag, ID, True)
            live = B.mask["v"][0] - B.mask[tag][V]
            y, u = ("y", V), ("u", V)
            B.add(y, 2, {V: live})
            B.add(u, 3, {7: live})
            B.d.put(y, u, live)
            add((V, "v"), y, ID, True)
            add((V, e), u, -ID, True)
        add("a", ("y", 3), S)
        add("b", ("y", 3), -S)
        add("r", ("u", 3), S)
        add((6, "v"), ("y", 6), -(B.mask["L"][6] @ ONES))
        tail = B.mask["r"][7] @ (ID-B.mask["L"][6])
        walk = tail @ (ID+LOWER.T)
        add("g", ("y", 6), S.T @ walk)
        add("b", ("y", 6), -walk)
        add("r", ("u", 6), walk)
        add((6, "a"), ("u", 6), -(tail @ LOWER.T))
    if family == "C":
        anchor = B.mask["z"][7]
        available = B.mask["v"][1]+B.mask["v"][4]
        extras = available - anchor
        B.add("extra", 2, {7: extras})
        for V in (3, 6):
            m = B.mask["v"][7-V]
            add((V, "v"), "z", m, True)
            add((V, "v"), "extra", m, True)
            add((V, "v"), "extra", -(m @ anchor @ ONES))
        e = B.mask["e"]
        edge_live = sum(e.values(), ZERO)
        add("e", "extra", -(edge_live @ (ID+LOWER.T) @ (ID - anchor @ ONES)))
    return B, W.on() @ M @ B.on(), W.on() @ P @ B.on()


def vertical(audit, family, r, Z, full):
    W = cones(Z)
    B, M, P = basis(family, Z, full, W)
    audit.complex(W, "two cones")
    audit.complex(B, "direct sum")
    audit.graded(M, W, B, 0, "comparison")
    audit.graded(P, W, B, 0, "pivots")
    audit.graded(P.T, B, W, 0, "pivot inverse")
    audit.eq(W.d @ M, M @ B.d, "vertical chain map")
    audit.eq(P.T @ P, B.on(), "left pivots")
    audit.eq(P @ P.T, W.on(), "right pivots")
    order = {name: i for i, name in enumerate(B.degree)}
    for (i, j), w in (P.T @ M - B.on()).items():
        if order[i] > order[j]:
            audit.zero(w, "lower blocks", i, j)
        elif i == j:
            audit.zero(w - w.hadamard(LOWER.T), "lower part", i)
    one = ONES
    n = ONES @ ONES
    if family == "C":
        count = B.on(["extra"]).size()
        audit.zero(3*count - (2*n - (2+(2*r) % 3)*one), "c_k")
    else:
        s = n - (2-int(r == 2))*one
        for V in (3, 6):
            audit.zero(B.on([("y", V)]).size() - s, "s_k", V)
            if family == "B":
                audit.zero(B.on([("u", V)]).size() - s, "s_k top", V)
    # On block u_6 the leading matrix is an upper triangular matrix of
    # ones. Its inverse takes first differences. All other diagonal blocks
    # are identity matrices. Invert the remaining strict upper blocks.
    E = B.on()
    if family == "B":
        key = ("u", 6)
        support = B.mask[key][7]
        E.put(key, key, -(support @ S.T @ support))
    N = E @ P.T @ M - B.on()
    audit.eq(N @ N @ N, Blocks(), "strict blocks")
    inv = (B.on()-N+N @ N) @ E @ P.T
    audit.eq(inv @ M, B.on(), "left inverse")
    audit.eq(M @ inv, W.on(), "right inverse")
    audit.graded(inv, B, W, 0, "vertical inverse")
    return W, B, M, inv


def extend(m, target_cones, source_cones, sign=1):
    lifted = m + sign*m.prefix(3, 3) + sign*m.prefix(6, 6)
    return target_cones.on() @ lifted @ source_cones.on()
