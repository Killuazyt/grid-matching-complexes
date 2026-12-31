"""Check the hand tables for the 5-primary module at 14.

Python 3.9 or newer, standard library. No group-algebra or boundary matrices.
The last test expands the tableau recursion to check the support independently.
"""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import factorial, prod

A = (7, 2, 1, 1, 1, 1, 1)
B = (6, 4, 4)
C = (6, 3, 3, 1, 1)
D = (6, 3, 2, 1, 1, 1)
F = (7, 4, 3)
G = (7, 3, 3, 1)
M = (A, B, C, D)
WORDS = ("01240132401340", "01403214032140", "01430212401340", "01240134302140")


def partitions(n, maximum=14):
    if n == 0:
        yield ()
    for row in range(min(n, maximum), 0, -1):
        for rest in partitions(n - row, row):
            yield (row,) + rest


def transpose(shape):
    return tuple(sum(row >= j for row in shape) for j in range(1, shape[0] + 1))


def degree(shape):
    # Hook formula, used only for the dimension cross-check.
    cols = transpose(shape)
    return factorial(sum(shape)) // prod(
        n + cols[j] - i - j - 1 for i, n in enumerate(shape) for j in range(n)
    )


def almost(shape):
    cols = transpose(shape)
    return all(row == cols[i] + 1 for i, row in enumerate(shape) if row > i)


def horizontal(large, small):
    a = large + (0,) * (15 - len(large))
    b = small + (0,) * (15 - len(small))
    return all(a[j] >= b[j] >= a[j + 1] for j in range(14))


def contents(shape):
    return tuple(j - i for i, row in enumerate(shape) for j in range(row))


def chain_shapes():
    selected = {}
    for k in range(3, 8):
        shapes = [x for x in partitions(2 * k) if almost(x)]
        keep = []
        total = 0
        for large in partitions(14):
            multiplicity = sum(horizontal(large, x) for x in shapes)
            total += multiplicity * degree(large)
            c = contents(large)
            if sum(c) % 5 == 0 and sum(x * x for x in c) % 5 == 2:
                keep.extend([large] * multiplicity)
        assert total == factorial(14) // (factorial(14 - 2 * k) * 2**k * factorial(k))
        selected[k] = tuple(keep)
    assert selected == {
        3: ((11, 3), (8, 3, 3)),
        4: ((8, 3, 3), F, G),
        5: (F, G, B, C),
        6: M,
        7: (),
    }
    for large in sorted(set(sum(selected.values(), ())), reverse=True):
        print(
            large, sum(contents(large)), [k for k in selected if large in selected[k]]
        )
    return selected


def remove(shape):
    for i, row in enumerate(shape):
        if i + 1 < len(shape) and row == shape[i + 1]:
            continue
        reduced = (row - 1,) if row > 1 else ()
        yield (row - 1 - i) % 5, shape[:i] + reduced + shape[i + 1 :]


def contained(small, large):
    return len(small) <= len(large) and all(i <= j for i, j in zip(small, large))


def add_within(shape):
    for i, row in enumerate(shape + (0,)):
        if i and row >= shape[i - 1]:
            continue
        target = shape[:i] + (row + 1,) + shape[i + 1 :]
        if any(contained(target, endpoint) for endpoint in M):
            yield (row - i) % 5, target


def paired_paths():
    table = Counter({((), x): 1 for x in M})
    sizes = []
    for k in range(8):
        sizes.append((len(table), sum(table.values())))
        if k == 7:
            break
        new = Counter()
        for (a, b), count in table.items():
            for (i, c), (j, d) in product(add_within(a), remove(b)):
                if (i + j) % 5 == 0:
                    new[c, d] += count
        table = new
    assert sizes == [
        (4, 4),
        (5, 6),
        (12, 15),
        (11, 24),
        (11, 44),
        (11, 66),
        (11, 126),
        (14, 252),
    ]
    print("Midpoint, number of paths")
    for (a, b), count in sorted(table.items()):
        print(a, b, count)
    total = sum(count * table[b, a] for (a, b), count in table.items())
    assert total == 4493
    return total


def dual(w):
    return "".join(str(-int(x) % 5) for x in reversed(w))


def projections(w):
    return tuple("".join(x for x in w if int(x) in (j, (j + 1) % 5)) for j in range(5))


def ideals(w):
    req = [
        sum(1 << i for i, a in enumerate(w[:j]) if (int(a) - int(b)) % 5 not in (2, 3))
        for j, b in enumerate(w)
    ]
    paths = Counter({0: 1})
    rows = []
    for k in range(len(w)):
        new = Counter()
        for mask, count in paths.items():
            for j, need in enumerate(req):
                if not mask & (1 << j) and need & mask == need:
                    new[mask | (1 << j)] += count
        rows.append(tuple(sorted(new.values())))
        paths = new
    assert len(paths) == 1
    print(w, "ideal counts", rows)
    return rows[-1][0]


@lru_cache(None)
def multiplicity(shape, word):
    if not word:
        return int(not shape)
    return sum(
        multiplicity(sub, word[:-1])
        for residue, sub in remove(shape)
        if str(residue) == word[-1]
    )


def hand_checks(tables, total):
    supports = []
    counts = []
    for w in WORDS:
        assert len(w) == 14
        p = projections(w)
        assert p[:2] + p[3:] == ("0101010", "12121", "43434", "0404040")
        supports.append(p[2])
        m = [sum(multiplicity(x, w) for x in tables[k]) for k in range(3, 8)]
        counts.append(tuple(m))
        print(w, "chain ranks", m, "size-six entries", [multiplicity(x, w) for x in M])
    assert supports == ["2323", "3232", "3223", "2332"]
    assert counts == [
        (0, 1, 2, 1, 0),
        (0, 0, 2, 2, 0),
        (0, 0, 1, 2, 0),
        (0, 2, 5, 4, 0),
    ]
    assert [projections(dual(w)) for w in WORDS] == [
        projections(WORDS[j]) for j in (0, 1, 3, 2)
    ]
    lengths = [ideals(w) for w in WORDS]
    assert lengths == [233, 233, 208, 208]
    assert (
        sum(l * c[3] * counts[j][3] for l, c, j in zip(lengths, counts, (0, 1, 3, 2)))
        == total
    )
    assert "212" in WORDS[2]
    assert projections("04310421032140") == projections(WORDS[1])
    assert projections("04102132430410") == projections(WORDS[0])
    assert projections("".join(str(-int(x) % 5) for x in WORDS[1])) == projections(
        WORDS[0]
    )
    for w in WORDS:
        assert [multiplicity(x, w) for x in M] == {
            WORDS[0]: [0, 0, 1, 0],
            WORDS[1]: [0, 1, 1, 0],
            WORDS[2]: [0, 0, 1, 1],
            WORDS[3]: [0, 1, 2, 1],
        }[w]


@lru_cache(None)
def tableaux(shape):
    if not shape:
        return Counter({"": 1})
    rows = Counter()
    for residue, sub in remove(shape):
        for w, n in tableaux(sub).items():
            rows[w + str(residue)] += n
    assert sum(rows.values()) == degree(shape)
    return rows


def expanded_check():
    counts = sum((tableaux(large) for large in M), Counter())
    both = {w for w in counts if dual(w) in counts}
    assert len(both) == 882
    assert sum(counts[w] * counts[dual(w)] for w in both) == 4493
    groups = Counter()
    for w in both:
        groups[projections(w)] += 1
        assert all(a != b for a, b in zip(w, w[1:]))
        if projections(w) == projections(WORDS[1]):
            assert not w.startswith("0432")
        if projections(w) == projections(WORDS[0]):
            assert not w.startswith("043")
    assert groups == Counter(
        {projections(w): n for w, n in zip(WORDS, (233, 233, 208, 208))}
    )
    print(
        "Paired words", len(both), "paired tableaux", 4493, "surviving dimension", 233
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    hand_checks(chain_shapes(), paired_paths())
    expanded_check()
