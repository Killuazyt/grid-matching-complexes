"""Integral algebraic Morse check independent of the paper's formulas."""

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from time import perf_counter

from direct import addmul, reps, rs, smith_small
from direct import homology as raw

size = getattr(int, "bit_count", lambda x: bin(x).count("1"))


def bits(mask):
    while mask:
        b = mask & -mask
        mask -= b
        yield b


def morse(n, g, t, counts=False, dense=False):
    adj, swap = rs(n, g, t)
    bc = {1 << i: a for i, a in enumerate(adj)}
    for b, a in list(bc.items()):
        for c in bits(a):
            bc[c] |= b
    pair = swap | swap << 1
    whole = (1 << len(adj)) - 1

    def flip(s):
        return (s & ~pair) | ((s & swap) << 1) | ((s >> 1) & swap)

    @lru_cache(None)
    def branch(B, free):
        # v is fixed so that matching by toggling v commutes with the involution.
        choices = B if free else B & ~pair

        def cost(p):
            k = size(B & ~bc[p])
            if not dense:
                return k
            return (k, -sum(size(B & ~bc[q]) for q in bits(B & ~bc[p])))

        v = min(bits(choices), key=cost, default=0)
        bad = B if not v else B & ~bc[v] & ~v
        children = []
        while bad:
            w = bad & -bad
            twins = w if free else w | flip(w)
            bad &= ~twins
            B &= ~twins
            children.append((w, twins, B & bc[w], free or w != twins))
        return v, children

    critical = defaultdict(list)

    def gen(B, free, face):
        v, children = branch(B, free)
        if not v:
            critical[size(face)].append(reps(face, swap))
        for w, twins, C, unpaired in children:
            gen(C, unpaired, face | w)

    gen(whole, False, 0)
    for li in critical.values():
        assert len(set(li)) == len(li)
    nums = {q: len(critical[q]) for q in sorted(critical)}
    if counts:
        return nums

    def classify(face):
        B = whole
        free = False
        rev = False
        chosen = 0
        while True:
            v, children = branch(B, free)
            if v & face:
                return -1, 0
            for w, twins, C, unpaired in children:
                if twins & face:
                    if not face & w:
                        assert not free and not rev
                        face = flip(face)
                        rev = True
                    chosen |= w
                    B, free = C, unpaired
                    break
            else:
                return (flip(v), flip(chosen)) if rev else (v, chosen)

    @lru_cache(300000)
    def proj(face):
        v, chosen = classify(face)
        if v < 0:
            return ()
        if not v:
            return ((face, 1),)
        # For an upper partner face+v, deleting any vertex outside the
        # preceding witness choices still leaves an upper partner.
        answer = {}
        upper = face | v
        for w in bits(chosen):
            x = reps(upper ^ w, swap)
            signs = size(upper & (w - 1)) + size(upper & (v - 1))
            for k, a in proj(x):
                answer[k] = answer.get(k, 0) + (a if signs % 2 else -a)
        return tuple((k, a) for k, a in answer.items() if a)

    def diff(face):
        result = {}
        val = 1
        for w in bits(face):
            for k, a in proj(reps(face ^ w, swap)):
                result[k] = result.get(k, 0) + a * val
            val = -val
        return {k: a for k, a in result.items() if a}

    ranks = Counter({k - 1: v for k, v in nums.items()})
    tors = {}
    for q in sorted(critical):
        if q - 1 not in critical:
            continue
        prev = set(critical[q - 1])
        pivots = {}
        residual = []
        for s in critical[q]:
            c = diff(s)
            assert set(c) <= prev
            # Isolate pivots that have coefficient one or two after previous
            # eliminations. A full Smith calculation is used on the residual.
            while c:
                k = max(c)
                if k not in pivots:
                    break
                addmul(c, pivots[k], -c[k])
            if c and abs(c[k]) == 1:
                if c[k] < 0:
                    c = {a: -u for a, u in c.items()}
                pivots[k] = c
            elif c:
                residual.append(c)
        for c in residual:
            while True:
                k = max((x for x in c if x in pivots), default=None)
                if k is None:
                    break
                addmul(c, pivots[k], -c[k])
        residual = [c for c in residual if c]
        # If every entry in the residual is even, factor two and look for
        # a second set of unit pivots before doing any dense operations.
        constant = 1
        if residual and all(a % 2 == 0 for c in residual for a in c.values()):
            constant = 2
            residual = [{k: a // 2 for k, a in c.items()} for c in residual]
        more = {}
        for c in residual:
            while c:
                k = max(c)
                target = more.get(k)
                if target is None:
                    break
                addmul(c, target, -c[k])
            if c and abs(c[k]) == 1:
                if c[k] < 0:
                    c = {a: -u for a, u in c.items()}
                more[k] = c
        if len(more) == len(residual):
            ds = [constant] * len(more)
        else:
            # Undoing triangular column operations is unnecessary.
            ds = [constant * u for u in smith_small([c for c in residual if c])]
        rank = len(pivots) + len(ds)
        ranks[q - 1] -= rank
        ranks[q - 2] -= rank
        if ds and max(ds) > 1:
            tors[q - 2] = tuple(a for a in ds if a > 1)
    stats = (nums, branch.cache_info().currsize, proj.cache_info().currsize)
    proj.cache_clear()
    branch.cache_clear()
    return stats, {i: r for i, r in ranks.items() if r}, tors


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    arg = argparse.ArgumentParser()
    arg.add_argument("--min", type=int, default=1)
    arg.add_argument("--max", type=int, default=7)
    arg.add_argument("--actions", default="rkh")
    arg.add_argument("--which", default="fixed,orbit")
    arg.add_argument("--counts", action="store_true")
    arg.add_argument("--raw", action="store_true")
    arg.add_argument(
        "--dense",
        action="store_true",
        help="prefer pivots with high-degree neighbours in ties",
    )
    cfg = arg.parse_args()
    for n in range(cfg.min, cfg.max + 1):
        for t in cfg.which.split(","):
            for g in cfg.actions:
                start = perf_counter()
                out = morse(n, g, t, cfg.counts, cfg.dense)
                if cfg.raw:
                    assert out[1:] == raw(n, g, t)[1:], (n, g, t, out, raw(n, g, t))
                if cfg.counts:
                    msg = out
                else:
                    msg = (*out[:2], {q: dict(Counter(a)) for q, a in out[2].items()})
                print(n, g, t, msg, round(perf_counter() - start, 3), flush=True)
