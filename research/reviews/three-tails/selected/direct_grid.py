"""Independent finite check for the two fixed tails. Python 3.9+, no packages."""

from collections import Counter, defaultdict
from itertools import permutations
import sys, time


def bits(x):
    while x:
        b = x & -x
        yield b
        x ^= b


def axpy(col, pivot, coeff):
    for i, v in pivot.items():
        w = col.get(i, 0) + coeff * v
        if w:
            col[i] = w
        elif i in col:
            del col[i]


def validate(C):
    for q, mask, col in C:
        s = {}
        for i, v in col.items():
            qp, mp, dp = C[i]
            assert v and qp == q - 1 and mp & ~mask == 0
            axpy(s, dp, v)
        assert not s


def cancel(C):
    """Cancel integral unit pairs only at equal labels."""
    rows = [set() for _ in C]
    for j, (_, _, d) in enumerate(C):
        for i in d:
            rows[i].add(j)
    alive = set(range(len(C)))
    todo = sorted(alive, key=lambda j: -len(C[j][2]))
    while todo:
        j = todo.pop()
        if j not in alive:
            continue
        q, m, c = C[j]
        candidates = (i for i, u in c.items() if abs(u) == 1 and C[i][1] == m)
        i = min(candidates, key=lambda i: len(rows[i]), default=None)
        if i is None:
            continue
        for k in list(rows[i]):
            if k == j:
                continue
            d = C[k][2]
            a = -c[i] * d[i]
            for h, v in c.items():
                w = d.get(h, 0) + a * v
                if w:
                    d[h] = w
                    rows[h].add(k)
                else:
                    del d[h]
                    rows[h].remove(k)
            todo.append(k)
        for k in rows[j]:
            del C[k][2][j]
        for k in (i, j):
            for h in C[k][2]:
                rows[h].remove(k)
            alive.remove(k)
    order = sorted(alive)
    idx = {i: j for j, i in enumerate(order)}
    R = [(C[i][0], C[i][1], {idx[h]: v for h, v in C[i][2].items()}) for i in order]
    validate(R)
    return R


def compose(C, stages):
    """Stages are (exterior edges, forbidden old rows, output labelling rule)."""
    labels = {}
    for sigma, forbidden, lab in stages:
        for i, (q, m, d) in enumerate(C):
            if not forbidden & m:
                labels[sigma, i] = (q + len(sigma), lab(m))
    ids = {s: j for j, s in enumerate(labels)}
    R = []
    for (sigma, i), (q, m) in labels.items():
        d = {}
        for k in range(len(sigma)):
            d[ids[sigma[:k] + sigma[k + 1 :], i]] = (-1) ** k
        for h, v in C[i][2].items():
            d[ids[sigma, h]] = (-1) ** len(sigma) * v
        R.append((q, m, d))
    validate(R)
    return cancel(R)


def next_column(C):
    stages = []
    for H in range(8):
        for V in (0, 3, 6):
            if H & V:
                continue
            pairs = tuple(bits(H)) + ((V,) if V else ())
            stages.append((pairs, H, lambda m, l=H | V: l))
    return compose(C, stages)


def add_tail(C, mode):
    # y,z are tail bits 2,4. a=zx, b=zy, c=xy.
    # Mixed mode additionally marks the edge c by bit 512.
    stages = []
    for F in range(512):
        rows = cols = 0
        ok = True
        for bit in bits(F):
            i, j = divmod(bit.bit_length() - 1, 3)
            if (rows >> i) & 1 or (cols >> j) & 1:
                ok = False
                break
            rows |= 1 << i
            cols |= 1 << j
        if not ok:
            continue
        for tail in (0, 5, 6, 3):
            if tail == 3 and mode == "P":
                continue
            if cols & tail:
                continue
            sigma = tuple(bits(F)) + ((512 + tail,) if tail else ())
            lab = F | (512 if tail == 3 and mode == "mixed" else 0)
            stages.append((sigma, rows, lambda _, l=lab: l))
    return compose(C, stages)


def small_diagonal(columns):
    # Euclidean isolation of pivots. Perform row and column operations until
    # the pivot divides the entire unused block before removing it.
    R = sorted(set(i for c in columns for i in c))
    A = [[c.get(i, 0) for c in columns] for i in R]
    answer = []
    while A and A[0]:
        v, i, j = min(
            ((abs(v), i, j) for i, r in enumerate(A) for j, v in enumerate(r) if v),
            default=(0, 0, 0),
        )
        if not v:
            break
        A[0], A[i] = A[i], A[0]
        for row in A:
            row[0], row[j] = row[j], row[0]
        if A[0][0] < 0:
            A[0] = [-x for x in A[0]]
        for i in range(1, len(A)):
            q = A[i][0] // v
            if q:
                A[i] = [x - q * y for x, y in zip(A[i], A[0])]
        for j in range(1, len(A[0])):
            q = A[0][j] // v
            if q:
                for row in A:
                    row[j] -= q * row[0]
        if any(A[0][1:]) or any(row[0] for row in A[1:]):
            continue
        bad = next((row for row in A[1:] if any(x % v for x in row)), None)
        if bad is not None:
            A[0] = [x + y for x, y in zip(A[0], bad)]
            continue
        answer.append(v)
        A = [row[1:] for row in A[1:]]
    assert all(y % x == 0 for x, y in zip(answer, answer[1:]))
    return answer


def diagonal(cols):
    rows = defaultdict(set)
    for j, c in enumerate(cols):
        for i in c:
            rows[i].add(j)
    todo = sorted(range(len(cols)), key=lambda j: -len(cols[j]))
    units = 0
    while todo:
        j = todo.pop()
        c = cols[j]
        i = min(
            (i for i, v in c.items() if abs(v) == 1),
            key=lambda i: len(rows[i]),
            default=None,
        )
        if i is None:
            continue
        for k in list(rows[i]):
            if k == j:
                continue
            d = cols[k]
            a = -d[i] * c[i]
            for h, v in c.items():
                w = d.get(h, 0) + a * v
                if w:
                    d[h] = w
                    rows[h].add(k)
                else:
                    del d[h]
                    rows[h].remove(k)
            todo.append(k)
        for h in c:
            rows[h].remove(j)
        cols[j] = {}
        units += 1
    return [1] * units + small_diagonal([c for c in cols if c])


def hom(C, F, relative=False):
    present = {
        i for i, (q, m, c) in enumerate(C) if not m & ~F and (not relative or m & 511)
    }
    count = Counter()
    matrices = defaultdict(list)
    for i in present:
        q, _, c = C[i]
        count[q - 1] += 1
        d = {h: v for h, v in c.items() if h in present}
        if d:
            matrices[q - 1].append(d)
    torsion = Counter()
    for q, columns in matrices.items():
        diag = diagonal(columns)
        count[q] -= len(diag)
        count[q - 1] -= len(diag)
        for v in diag:
            if v != 1:
                torsion[q - 1, v] += 1
    assert all(x >= 0 for x in count.values())
    return +count, +torsion


def image_rank(old, target, rel):
    rank = Counter()
    for q in range(-1, 1 + max(list(old) + list(target) + list(rel) + [0])):
        rank[q] = target[q] - rel[q] + old[q - 1] - rank[q - 1]
        assert 0 <= rank[q] <= min(old[q], target[q])
    return +rank


TRIPLES = [
    (sum(1 << (3 * i + j) for i, j in enumerate(p)), p.index(2))
    for p in permutations(range(3))
]


def stats(F):
    c = Counter(r for t, r in TRIPLES if t & ~F == 0)
    return sum(c.values()), sum(x == 2 for x in c.values())


def torsion_expected(n, t, d, mode):
    # Count paths with terminal B_k carrying torsion by truncated products.
    e = int(t == 3)
    if (mode == "P" and d < 2) or (mode == "K" and t < 3):
        return Counter()

    def mul(a, b):
        c = Counter()
        for i, x in a.items():
            for j, y in b.items():
                if i + j <= n:
                    c[i + j] += x * y
        return +c

    def shift(a, k, factor=1):
        return Counter({i + k: v * factor for i, v in a.items() if i + k <= n})

    geom = Counter({i: 1 for i in range(n + 1)})
    S = Counter({i: (2 * i + 2) // 3 for i in range(n + 1)})
    Q = Counter({0: 1})
    for i in range(1, n + 1):
        Q[i] = Q[i - 1] + Q[i - 3]
    ending = shift(mul(mul(S, Q), geom), 7 + e, 2)
    returns = shift(mul(mul(mul(S, S), Q), Counter({0: 1}) + shift(S, 1, 2)), 8, 2)
    answer = Counter()
    for j in range(1 + n // 10):
        if ending[n]:
            answer[n + j, 3] = ending[n]
        ending = mul(ending, returns)
    return +answer


def run(last=10, exhaustive=8):
    print("n mode checked cells old-free full-free full-torsion full-image-free")
    start = time.monotonic()
    C = [(0, 7, {})]
    for n in range(1, last + 1):
        C = next_column(C)
        for mode in ["P", "K"]:
            Y = add_tail(C, mode)
            O, Ot = hom(Y, 0)
            assert not Ot
            masks = (
                list(range(512))
                if n <= exhaustive
                else sorted(
                    {
                        0,
                        32,
                        98,
                        161,
                        227,
                        511,
                        *(511 ^ (1 << j) for j in range(9)),
                        *(
                            511 ^ (1 << j) ^ (1 << k)
                            for j in range(9)
                            for k in range(j + 1, 9)
                        ),
                    }
                )
            )
            oldsum = sum(O.values())
            for F in masks:
                t, d = stats(F)
                H, T = hom(Y, F)
                R, RT = hom(Y, F, True)
                I = image_rank(O, H, R)
                assert not RT, (mode, n, F, "relative", RT)
                assert (sum(I.values()) == oldsum) == (
                    n <= 7 or (d == 0 if mode == "P" else t == 0)
                ), (n, mode, F, O, I)
                assert T == torsion_expected(n, t, d, mode), (
                    n,
                    mode,
                    F,
                    T,
                    torsion_expected(n, t, d, mode),
                )
                if n == 8 and mode == "P" and F in [32, 98, 161, 227, 511]:
                    print("path fork", F, "image", dict(I), "torsion", dict(T))
            print(
                n,
                mode,
                len(masks),
                len(Y),
                dict(O),
                dict(H),
                dict(T),
                dict(I),
                flush=True,
            )
    print("verified in %.2f seconds" % (time.monotonic() - start))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    run(*map(int, sys.argv[1:]))
