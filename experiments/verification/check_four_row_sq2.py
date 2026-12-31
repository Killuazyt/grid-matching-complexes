"""Compute the Sq^2 matrix for the 4-by-13 matching complex over F_2.

The cochains are evaluated on original simplices via both maps of an
integral chain contraction. The temporary files are created and consumed
inside one run. Only the standard library is needed, Python 3.9+.
"""

from argparse import ArgumentParser
from array import array
from collections import Counter
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from edge_cones import Cell, attach, check, ranks  # noqa: E402
from four_row_chains import eliminate  # noqa: E402


def require(condition, *details):
    if not condition:
        raise ArithmeticError(details)


class Trace:
    """One file set per processed vertex. All recorded coefficients are mod 2."""

    def __init__(self, directory):
        self.root = Path(directory)
        self.length = 0
        self.sizes = [0]

    def step(self, cells, lift, keep=None):
        """The new basis before cancellation is old cells, then the lifted cells."""
        n = len(self.sizes)
        require(len(cells) == n + len(lift), "wrong step size")
        grades = array("I", (g.size for g in cells))
        require(all(grades[j] == self.sizes[j] for j in range(n)), "old size")
        require(
            all(grades[n + j] == self.sizes[i] + 1 for j, i in enumerate(lift)),
            "lift size",
        )
        back, forward = array("I"), array("I")
        alive = bytearray([1]) * len(cells)

        def record(i, j, column, row):
            # Projection sends i to the rest of the pivot column, j to zero.
            # The back records have their lengths last for reverse traversal.
            alive[i] = alive[j] = 0
            start = len(back)
            back.extend(u for u, a in column.items() if a % 2)
            back.extend((i, len(back) - start))
            # The section adds j to every other source with odd entry in row i.
            forward.extend((j, 0))
            offset = len(forward) - 1
            forward.extend(u for u in row if u != j and cells[u].boundary[i] % 2)
            forward[offset] = len(forward) - offset - 1

        out = cells if keep is None else eliminate(cells, keep, record)
        survive = array("I", (j for j, a in enumerate(alive) if a))
        require(
            len(survive) == len(out)
            and all(cells[j] is g for j, g in zip(survive, out)),
            "survivors",
        )
        self.sizes = [g.size for g in out]
        prefix = str(self.length)
        with (self.root / (prefix + ".meta")).open("wb") as stream:
            header = array("I", [n, len(lift), len(survive)])
            for block in (header, lift, survive, grades):
                block.tofile(stream)
        for suffix, block in ((".back", back), (".forward", forward)):
            with (self.root / (prefix + suffix)).open("wb") as stream:
                block.tofile(stream)
        self.length += 1
        return out

    def read(self, step, suffix):
        result = array("I")
        result.frombytes((self.root / (str(step) + suffix)).read_bytes())
        return result

    def meta(self, step):
        x = self.read(step, ".meta")
        n, r, m = x[:3]
        return n, x[3 : 3 + r], x[3 + r : 3 + r + m], x[3 + r + m :]


def grid(trace):
    cells = [Cell(0, 0, {})]

    def add(edge, keep):
        lift = array("I", (j for j, g in enumerate(cells) if not g.used & edge))
        attach(cells, edge, 0)
        return trace.step(cells, lift, keep)

    for col in range(13):
        if col:
            for b in (1, 2, 4, 8):
                cells = add(b | (b << 4), 255 ^ (2 * b - 1))
            for g in cells:
                require(not g.used & 15, "retained old endpoint")
                g.used >>= 4
        for edge in (3, 6, 12):
            cells = add(edge, 15)
    cells = trace.step(cells, array("I"), 0)
    require(ranks(cells, 0) == {16: 43, 17: 47401, 18: 2141}, "grid ranks")


def reverse(trace, coordinate):
    """Pull a terminal coordinate back through the projections.

    Each basis vector at a cut stores a column of bits. Before processing
    the next simplicial vertex, split the column map into its absence and
    presence parts. Keep a homogeneous basis of the possible column pairs.
    """
    sizes = [trace.sizes[coordinate]]
    values = [0] * len(trace.sizes)
    values[coordinate] = 1
    rules = []
    for step in reversed(range(trace.length)):
        old, lift, survive, grades = trace.meta(step)
        raw = [0] * len(grades)
        require(len(values) == len(survive), "reverse step")
        for j, v in zip(survive, values):
            raw[j] = v
        log = trace.read(step, ".back")
        pos = len(log)
        while pos:
            i, length = log[pos - 2], log[pos - 1]
            pos -= length + 2
            require(pos >= 0 and not raw[i], "bad reverse pivot")
            for j in log[pos : pos + length]:
                raw[i] ^= raw[j]

        width = len(sizes)
        for j, index in enumerate(lift):
            raw[index] |= raw[old + j] << width
        pivots, cache, values = {}, {0: 0}, []
        before, columns = [], []
        mask = (1 << width) - 1
        for i in range(old):
            v = raw[i]
            if v not in cache:
                reduced, col = v, 0
                while reduced:
                    t = reduced.bit_length() - 1
                    if t not in pivots:
                        s = len(before)
                        pivots[t] = reduced, s
                        col ^= 1 << s
                        d = grades[i]
                        before.append(d)
                        absent, present = reduced & mask, reduced >> width
                        columns.append((absent, present))
                        require(
                            all(sizes[j] == d for j in bits(absent)),
                            "wrong absence degree",
                        )
                        require(
                            all(sizes[j] == d + 1 for j in bits(present)),
                            "wrong presence degree",
                        )
                        break
                    r, p = pivots[t]
                    col ^= 1 << p
                    reduced ^= r
                cache[v] = col
            values.append(cache[v])
        # Verify every factorization, including all repeated columns.
        for i, coords in enumerate(values):
            x = 0
            for j in bits(coords):
                require(before[j] == grades[i], "mixed input degrees")
                lo, hi = columns[j]
                x ^= lo | (hi << width)
            require(x == raw[i], "incorrect binary factorization")
        rules.append((before, width, columns))
        sizes = before
    require(sizes == [0] and values == [1], "initial state")
    return rules[::-1]


def bits(value):
    while value:
        b = value & -value
        yield b.bit_length() - 1
        value ^= b


def tensor_step(rule, order):
    """Two copies of the input and the parity partition of omitted positions."""
    before, width, columns = rule
    r = len(before)

    def tensor(x, y):
        # Bit (a,b) is at position a*width+b.
        return sum(y << (a * width) for a in bits(x))

    both = [[], []]
    omit = [[], []]
    for absent, present in columns:
        for u, v in columns:
            both[0].append(tensor(absent, u))
            both[1].append(tensor(present, v))
            omit[0].append(tensor(absent, v))
            omit[1].append(tensor(present, u))
    cache = {}

    def advance(d, present, value):
        if not value:
            return 0
        key = d, present, value
        if key in cache:
            return cache[key]
        out = 0
        for j in bits(value):
            out ^= both[present][j]
            if present:
                a, b = divmod(j, r)
                i, h = d - before[a], d - before[b]
                require(0 <= i <= order and 0 <= h <= order, "invalid omissions")
                skip = (d + i + h) % 2
                if (h if skip else i) < order:
                    out ^= omit[skip][j]
        cache[key] = out
        return out

    return advance


def evaluate(trace, rules, output_size, order):
    """Push the tensor calculation onto the terminal cycles via the sections."""
    values = [1]
    for step, rule in enumerate(rules):
        old, lift, survive, grades = trace.meta(step)
        require(len(values) == old, "forward step")
        transition = tensor_step(rule, order)
        raw = [transition(grades[j], 0, v) for j, v in enumerate(values)]
        raw.extend(transition(grades[j], 1, values[j]) for j in lift)
        log = trace.read(step, ".forward")
        pos = 0
        while pos < len(log):
            j, length = log[pos], log[pos + 1]
            pos += 2
            if raw[j]:
                for other in log[pos : pos + length]:
                    raw[other] ^= raw[j]
            pos += length
        require(pos == len(log), "bad forward pivot")
        values = [raw[j] for j in survive]
    require(all(v in (0, 1) for v in values), "terminal coordinate")
    return [j for j, v in enumerate(values) if v and trace.sizes[j] == output_size]


def columns(trace, base_size, order):
    """Return the mod-two matrix by the support of each column."""
    matrix = {}
    width = 0
    for j, d in enumerate(trace.sizes):
        if d == base_size:
            rules = reverse(trace, j)
            width = max(width, max(len(rule[0]) for rule in rules))
            matrix[j] = evaluate(trace, rules, base_size + order, order)
    return matrix, width


def positive_control():
    """Suspension of the staircase triangulation of RP^2 times RP^2.

    A one-dimensional image for Sq^2 in degrees 3 to 5 follows from the
    ordinary cup square in degree 2 before suspension. Construct all faces
    directly and cancel only after the last vertex has been processed.
    """
    facets = [
        tuple(map(int, t)) for t in "012 013 024 035 045 125 134 145 234 235".split()
    ]
    incidence = Counter(e for tri in facets for e in combinations(tri, 2))
    require(incidence == {e: 2 for e in combinations(range(6), 2)}, "control edges")
    # A simple two-regular graph on five vertices must be a pentagon.
    for i in range(6):
        link = Counter(j for tri in facets if i in tri for j in tri if i != j)
        require(link == {j: 2 for j in range(6) if i != j}, "control link")
    faces = set()
    for a in facets:
        for b in facets:
            for right in combinations(range(4), 2):
                x, y = 0, 0
                simplex = [6 * a[x] + b[y]]
                for j in range(4):
                    if j in right:
                        x += 1
                    else:
                        y += 1
                    simplex.append(6 * a[x] + b[y])
                for apex in (36, 37):
                    full = simplex + [apex]
                    for d in range(7):
                        faces.update(combinations(full, d))

    with TemporaryDirectory() as directory:
        t = Trace(directory)
        basis = [()]
        index = {(): 0}
        cells = [Cell(0, 0, {})]
        for v in range(38):
            lift = array("I", (i for i, f in enumerate(basis) if f + (v,) in faces))
            for i in lift:
                f = basis[i] + (v,)
                boundary = {index[f[:j] + f[j + 1 :]]: (-1) ** j for j in range(len(f))}
                index[f] = len(cells)
                basis.append(f)
                cells.append(Cell(len(f), 0, boundary))
            cells = t.step(cells, lift)
        require(len(cells) == len(faces), "control faces")
        check(cells)
        cells = t.step(cells, array("I"), 0)
        require(
            all(a % 2 == 0 for g in cells for a in g.boundary.values()),
            "control has residual binary differential",
        )
        require(Counter(t.sizes) == {3: 2, 4: 3, 5: 2, 6: 1}, "control ranks")
        identity, _ = columns(t, 4, 0)
        require(all(x == [j] for j, x in identity.items()), "Sq^0 control")
        matrix, _ = columns(t, 4, 2)
        require(any(matrix.values()), "Sq^2 control should have rank one")
        print("OK. Positive control has Sq^2 rank one.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--control-only", action="store_true")
    args = parser.parse_args()
    positive_control()
    if args.control_only:
        return
    with TemporaryDirectory() as directory:
        t = Trace(directory)
        grid(t)
        matrix, width = columns(t, 17, 2)
        require(len(matrix) == 43 and not any(matrix.values()), "nonzero Sq^2")
        require(width == 42, "unexpected evaluator width", width)
        print(
            f"OK. All 43 columns of Sq^2 into rank 2141 vanish. Maximum width {width}."
        )


if __name__ == "__main__":
    main()
