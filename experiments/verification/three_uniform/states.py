"""Unbounded models for the three families in Proposition 4.1."""
from blocks import Blocks, Cells
from words import FIRST, ID, LAST, LOWER, ONES, ZERO, S, require, residue


def last(live):
    return live - live @ S.T @ live @ S


def first(live):
    return live - live @ S @ live @ S.T


def ab(family, r, live):
    """live is the projection onto 0,...,p. Store gamma_(i+1) at i."""
    X = Cells()
    end = last(live)
    v = live - FIRST if r == 1 else live
    left = first(v)
    inner = live - FIRST
    beta = live if r == 2 else inner
    a = family == "A"
    if a:
        X.add("v", 0, {0: v, 2: live-v})
        X.add("a", 1, {3: inner})
        X.add("g", 1, {6: live-end})
        X.add("mu", 1, {3: end})
        X.add("nu", 1, {6: end})
    else:
        X.add("v", 0, {0: v})
        X.add("a", 1, {1: v})
        X.add("g", 1, {4: v, 5: live-v})
        X.add("L", 1, {6: left})
        X.add("R", 1, {3: end})
        X.add("rL", 2, {7: left})
        X.add("rR", 2, {7: end})
    X.add("b", 1, {5 if a else 2: beta})
    X.add("r", 2, {7: inner})
    put = X.d.put
    put("v", "a", ID - S.T)
    for e in (("g", "b", "mu", "nu") if a else ("g", "b", "L", "R")):
        put("v", e, ID)
    put("a", "r", ID)
    put("b", "r", -ID)
    put("g", "r", S.T)
    if not a:
        put("a", "rL", ID)
        put("L", "rL", -ID)
        put("g", "rR", ID)
        put("R", "rR", -ID)
    X.d = X.on() @ X.d @ X.on()
    return X


def colours(r, live):
    return {1 << i: live @ residue((i-1-r) % 3) for i in range(3)}


def path(r, live):
    """A nonempty path. Choose its first vertex of colour other than 2."""
    X = Cells()
    v = colours(r, live)
    anchor = FIRST if r != 0 else S @ FIRST @ S.T
    X.add("v", 0, v)
    X.add("e", 1, {m | (m//2 if m > 1 else 4): P @ (ID-FIRST)
                   for m, P in v.items()})
    X.add("z", 1, {7: anchor})
    X.d.put("v", "e", (ID - S.T) @ (live - FIRST))
    X.d.put("v", "z", anchor)
    return X


def models(family, r):
    # N=p+2 for A,B and N=k+1 for C.
    prev = ID - LAST
    if family == "C":
        X = path(r, prev)
        Y = path((r+1) % 3, ID)
        omit = ("z",)
    else:
        require(family in ("A", "B"))
        X = ab(family, r, prev)
        Y = ab(family, (r+1) % 3, prev if r == 1 else ID)
        omit = ("mu", "nu") if family == "A" else ("L", "R", "rL", "rR")
    return X, Y.cut(omit, 1), Y.cut(shift=1)


def homotopy(family, r, X, U):
    """A degree-one map on X(U). The old mask need not be preserved."""
    h = Blocks()
    put = h.put
    if family == "C":
        if U == 7:
            A = X.mask["z"][7]
            put("z", "v", A @ ONES)
            put("e", "v", (ID+LOWER.T) @ (ID - A @ ONES))
        else:
            # Every proper run has length at most two.
            put("e", "v", ID)
    else:
        if U == 7:
            put("r", "b", -ID)
            if family == "B":
                put("rL", "L", -ID)
                put("rR", "R", -ID)
        if family == "A":
            if U in (3, 7):
                put("mu", "v", ONES)
                put("a", "v", -LOWER)
            if U == 6:
                put("g", "v", ID)
                put("nu", "v", ID)
            if U == 5:
                put("b", "v", ID)
        elif U & 1:
            put("a", "v", ID+LOWER.T)
        elif U in (4, 6):
            if U == 6 and r == 0:
                put("L", "v", FIRST)
                put("g", "v", ID-FIRST)
            else:
                put("g", "v", ID)
        elif U == 2:
            put("b", "v", ID)
    P = X.on(sub=U)
    return P @ h @ P


def representatives(family, r, X, Z, H):
    """Leading representatives and a left inverse on each exact mask.

    Types of the new horizontal complex Z agree with the next state.
    The matrices are indexed (old, new). The inverse is specified by
    transposing a subset of signed leading entries.
    """
    M, pick = Blocks(), Blocks()

    def add(i, j, w, pivot=True):
        M.put(i, j, w)
        if pivot:
            pick.put(i, j, w)

    # A new index j addresses old index t=j-delta.
    b = family == "B"
    delta = ID if r == 1 else S.T
    prev = ID - LAST
    end = last(prev)
    if family == "C":
        if H in (1, 2, 4):
            add("v", "v", FIRST + S.T)
        elif H in (3, 5, 6):
            add("v", "e", -S.T if H == 5 else S.T)
    elif H == 0 or (b and H == 2):
        # At t=-1 the beta_0 representative uses the filling at t=0.
        new, sign = ("v", 1) if H == 0 else ("b", -1)
        beta0 = FIRST if r == 2 and H == 0 else ZERO
        fill = delta + beta0
        add("g", new, sign*delta)
        add("b", new, sign*beta0)
        if b:
            add("a", new, -sign*((ID+LOWER.T) @ fill), False)
        else:
            add("nu", new, sign*delta)
            add("mu", new, -sign*(ONES @ fill), False)
            add("a", new, sign*(LOWER @ fill), False)
    elif family == "A":
        if H == 2 and r == 0:
            add("v", "v", FIRST)
        if H in (3, 5, 6, 7):
            col = {3: "a", 5: "b", 6: "g", 7: "r"}[H]
            add("v", col, -(S if r == 1 else ID) if H == 6 else -delta)
    elif H == 7:
        add("v", "r", delta)
    elif H == 5 and r == 0:
        add("v", "g", -FIRST)
    elif H == 4:
        # For t<p take a_(t+1)-beta_(t+1), otherwise a_p-R.
        right = S if r == 1 else ID
        # For r=1 the final row t=p would shift to the spare coordinate.
        add("b", "g", -right)
        add("R", "g", -delta)
        fill = prev @ right + end @ delta
        add("a", "g", (ID+LOWER.T) @ fill, False)
    elif H == 1:
        # Initial column is L-g_0 (r=0) or L-beta_l. Other columns
        # are beta_t-g_t, the adjacent differences of the walk in mask 6.
        first_col = S @ FIRST @ S.T if r == 0 else FIRST
        add("L", "a", ONES @ first_col)
        add("g", "a", -(delta @ (ID-first_col)))
        add("b", "a", delta @ (ID-first_col), False)
        if r == 0:
            add("g", "a", -(ONES @ first_col).hadamard(FIRST @ ONES), False)
        else:
            add("b", "a", -(first(X.mask["b"][2]) @ ONES @ first_col), False)
    rows, cols = X.on(sub=7-H), Z.on(exact=H)
    return rows @ M @ cols, cols @ pick.T @ rows
