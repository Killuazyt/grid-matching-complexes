"""Input bases and transition paths from §4, separate from graph insertion."""

from functools import lru_cache

from complexes import check


def refl(s):
    return ((s & 1) << 2) | (s & 2) | ((s & 4) >> 2)


def build(X, k, flip, segment=None):
    """Construct the unshifted state. In A and B segment may override p-l."""
    C, pos = [], {}

    def add(name, q, mask, *terms):
        boundary = {}
        for term in terms:
            target = term.lstrip("-")
            # B in residue one uses v_0 = 0.
            if X == "B" and k % 3 == 1 and target == "v0":
                continue
            boundary[pos[target]] = -1 if term.startswith("-") else 1
        pos[name] = len(C)
        C.append((q, refl(mask) if flip else mask, boundary))

    if X == "J":
        add("j", 0, k)
    elif X in ("A", "B"):
        first = int(k % 3 == 1)
        p = (2 * k + 1) // 3 if segment is None else first + segment
        I = range(int(k % 3 != 2), p + 1)
        for i in range(first if X == "B" else 0, p + 1):
            add(f"v{i}", 0, 2 if i == 0 and first else 0)
        for i in range(1, p + 1):
            add(f"a{i}", 1, 3 if X == "A" else 1, f"v{i}", f"-v{i - 1}")
        for i in I:
            add(f"b{i}", 1, 5 if X == "A" else 2, f"v{i}")
        for i in range(1, p + 1 + (X == "B")):
            mask = 6 if X == "A" else (5 if first and i == 1 else 4)
            add(f"g{i}", 1, mask, f"v{i - 1}")
        if X == "A":
            add("mu", 1, 3, f"v{p}")
            add("nu", 1, 6, f"v{p}")
        else:
            if not first:
                add("a0", 1, 1, "v0")
            add("L", 1, 6, f"v{first}")
            add("R", 1, 3, f"v{p}")
            add("rL", 2, 7, f"a{first}", "-L")
            add("rR", 2, 7, f"g{p + 1}", "-R")
        for i in range(1, p + 1):
            add(f"r{i}", 2, 7, f"a{i}", f"-b{i}", f"g{i}")
    elif X == "C":
        masks = [1 << ((i + k + 1) % 3) for i in range(k)] or [3]
        for i, mask in enumerate(masks):
            add(f"v{i}", 0, mask)
            if i:
                add(f"e{i}", 1, mask | masks[i - 1], f"v{i}", f"-v{i - 1}")
        add("fill", 1, 7, "v0")
    elif X == "D":
        add("x", 0, 0)
        add("e4", 1, 4, "x")
        add("e3", 1, 3, "x")
        add("r", 2, 7, "e4", "-e3")
    elif X == "E":
        add("x5", 0, 5)
        add("x6", 0, 6)
        add("e", 1, 7, "x6", "-x5")
    elif X == "G":
        add("x", 0, 0)
        for s in (1, 2, 6):
            add(f"e{s}", 1, s, "x")
        add("r", 2, 7, "e1", "-e6")
    else:
        raise ValueError(X)
    check(C)
    return C, list(pos)


@lru_cache(None)
def state(X, k, flip):
    return build(X, k, flip)[0]


def artstate(X, k, m):
    """Return named cells at a segment index, including the intervening ones."""
    C, names = build(X, k, 0, segment=m)
    return {
        name: (q, s, {names[i]: v for i, v in d.items()})
        for name, (q, s, d) in zip(names, C)
    }


def step(X, k, f, h):
    """List each (state, multiplicity), using f for reflection and h for shift."""
    if X == "J" and k == 7:
        return [(("A", 0, 0, h), 1)]
    if X == "J":
        return [(("D", 0, f, h), 1), (("J", 3, 1 - f, h + 1), 1)]
    if X == "D":
        return [(("E", 0, f, h + 2), 1)]
    if X == "E":
        return [(("G", 0, f, h), 1), (("J", 3, f, h + 1), 1)]
    if X == "G":
        return [(("B", 0, f, h + 1), 1), (("C", 0, f, h + 2), 1)]
    if X == "C":
        return [(("C", k + 1, f, h + 1), 1), (("J", 7, 0, h + 2), 2 * k // 3)]
    assert X in ("A", "B")
    exit_state = ("J", 3) if X == "A" else ("C", 0)
    return [((X, k + 1, f, h + 1), 1)] + [
        ((*exit_state, t, h + 2), (2 * k + 2) // 3) for t in (0, 1)
    ]
