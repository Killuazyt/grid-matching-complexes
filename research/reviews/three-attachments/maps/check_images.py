"""Finite cross-check of the edgeless-tail image table.

Build the incoming boundary of the extended terminal state directly.
Check every subset of the nine possible joining edges to three added
vertices, including orientations of the intermediate states.
No project modules or data files are needed.
"""
from itertools import combinations, product
from collections import Counter
from argparse import ArgumentParser


def lin(*terms):
    result = Counter()
    for scale, term in terms:
        if isinstance(term, str):
            term = {term: 1}
        for key, val in term.items():
            result[key] += scale * val
    return {key: val for key, val in result.items() if val}


def minus(a, b):
    return lin((1, a), (-1, b))


def refl(mask):
    return (mask & 2) | ((mask & 1) << 2) | ((mask & 4) >> 2)


class State:
    def __init__(self, name, degree):
        self.name = name
        self.q = degree
        self.cells = [{}, {}, {}]
        self.cycles = {}

    def add(self, degree, name, mask, boundary=None):
        if isinstance(boundary, str):
            boundary = {boundary: 1}
        boundary = boundary or {}
        if degree:
            double = Counter()
            for key, value in boundary.items():
                mk, bd = self.cells[degree-1][key]
                assert mk | mask == mask
                for item, coeff in bd.items():
                    double[item] += coeff * value
            assert not any(double.values())
        self.cells[degree][name] = mask, boundary

    def verify_cycles(self):
        for chain in self.cycles.values():
            d = Counter()
            for key, coeff in chain.items():
                for v, t in self.cells[self.q][key][1].items():
                    d[v] += coeff * t
            assert not any(d.values())

    def reflect(self):
        out = State(self.name + "'", self.q)
        for degree, cells in enumerate(self.cells):
            for name, (mask, boundary) in cells.items():
                out.add(degree, name, refl(mask), boundary)
        out.cycles = self.cycles
        return out

    def test_complex(self, joins):
        q = self.q
        # Coordinates in degree q are the old q-cells and the cells
        # consisting of one joining edge over an old (q-1)-cell.
        rows = {(z, None): i for i, z in enumerate(self.cells[q])}
        if q:
            for z, (mask, _) in self.cells[q-1].items():
                for f in joins:
                    if not mask & f[0]:
                        rows[z, f] = len(rows)

        def old(chain):
            return {rows[z, None]: v for z, v in chain.items()}

        boundaries = [old(b) for _, b in self.cells[q+1].values()]
        for z, (mask, b) in self.cells[q].items():
            for f in joins:
                if mask & f[0]:
                    continue
                column = {rows[z, None]: 1}
                for x, v in b.items():
                    column[rows[x, f]] = -v
                boundaries.append(column)
        if q:
            for z, (mask, _) in self.cells[0].items():
                for f, g in combinations(joins, 2):
                    if (mask & (f[0] | g[0]) or f[0] == g[0]
                            or f[1] == g[1]):
                        continue
                    boundaries.append({rows[z, f]: 1, rows[z, g]: -1})
        return boundaries, {key: old(c) for key, c in self.cycles.items()}


def family(kind, k):
    state = State(kind + str(k), 1)
    lam = k % 3
    p = (2*k+1)//3
    lo = int(lam == 1)
    inds = range(int(lam != 2), p+1)
    for i in range(0 if kind == 'A' else lo, p+1):
        state.add(0, f'v{i}', 2 if lo and i == 0 else 0)
    if kind == 'A':
        for i in range(1, p+1):
            state.add(1, f'a{i}', 3, minus(f'v{i}', f'v{i-1}'))
            state.add(1, f'g{i}', 6, f'v{i-1}')
        for i in inds:
            state.add(1, f'b{i}', 5, f'v{i}')
        state.add(1, 'm', 3, f'v{p}')
        state.add(1, 'n', 6, f'v{p}')
        a = [{'m': 1, **{f'a{j}': -1 for j in range(i+1, p+1)}}
             for i in range(p+1)]
        g = [f'g{i+1}' if i < p else 'n' for i in range(p+1)]
    else:
        for i in range(lo, p+1):
            bd = minus(f'v{i}', f'v{i-1}') if i > lo else f'v{i}'
            state.add(1, f'a{i}', 1, bd)
        for i in range(p+1):
            state.add(1, f'g{i+1}', 5 if i < lo else 4,
                      None if i < lo else f'v{i}')
        for i in inds:
            state.add(1, f'b{i}', 2, f'v{i}')
        state.add(1, 'L', 6, f'v{lo}')
        state.add(1, 'R', 3, f'v{p}')
        state.add(2, 'rL', 7, minus(f'a{lo}', 'L'))
        state.add(2, 'rR', 7, minus(f'g{p+1}', 'R'))
        a = [{f'a{j}': 1 for j in range(lo, i+1)} for i in range(p+1)]
        g = [f'g{i+1}' for i in range(p+1)]
    for i in range(1, p+1):
        state.add(2, f'r{i}', 7, {f'a{i}': 1, f'b{i}': -1, f'g{i}': 1})
    w = {i: minus(g[i], a[i]) for i in range(p+1)}
    if lam == 2:
        w[-1] = minus('b0', a[0])
    state.cycles = {i: minus(z, w[0]) if kind == 'A' and i else z
                    for i, z in w.items()}
    assert len(w) == (2*k+2)//3+1
    return state


def fixed():
    for mask in (3, 6, 7):
        j = State(f'J{mask}', 0)
        j.add(0, 'x', mask)
        j.cycles = {0: {'x': 1}}
        yield j
    e = State('E', 0)
    e.add(0, 'x', 5)
    e.add(0, 'y', 6)
    e.add(1, 'r', 7, minus('y', 'x'))
    e.cycles = {0: {'y': 1}}
    yield e
    yield e.reflect()
    g = State('G', 1)
    g.add(0, 'v', 0)
    for i in (1, 2, 6):
        g.add(1, f'e{i}', i, 'v')
    g.add(2, 'r', 7, minus('e1', 'e6'))
    g.cycles = {0: minus('e1', 'e2')}
    yield g
    yield g.reflect()


def predicted(state, joins):
    name = state.name.rstrip("'")
    rows = {refl(i) if state.name.endswith("'") else i for i, j in joins}
    pair = any(i != ii and j != jj for (i, j), (ii, jj)
               in combinations(joins, 2))
    all_keys = set(state.cycles)
    if not rows:
        return all_keys
    if name[0] == 'A':
        if not pair:
            return all_keys
        if rows == {1, 4}:
            return all_keys & {-1}
        if rows == {1, 2}:
            return {0}
        if rows == {2, 4}:
            return {max(all_keys)}
        return set()
    if name[0] == 'B':
        return all_keys & {-1} if rows == {2} else set()
    return all_keys if {'J7': True, 'J3': 4 not in rows,
                        'J6': 1 not in rows, 'G': rows == {2},
                        'E': rows == {4}}[name] else set()


def grow(basis, vec, prime):
    vec = {i: val % prime for i, val in vec.items() if val % prime}
    while vec:
        row = max(vec)
        coeff = vec[row]
        if row not in basis:
            inv = pow(coeff, -1, prime)
            basis[row] = {i: (v*inv) % prime for i, v in vec.items()}
            return True
        for i, v in basis[row].items():
            value = (vec.get(i, 0) - coeff*v) % prime
            if value:
                vec[i] = value
            else:
                vec.pop(i, None)
    return False


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--through', type=int, default=8)
    parser.add_argument('--vertices', type=int, default=3)
    parser.add_argument('--primes', nargs='+', type=int, default=[2, 3, 101])
    args = parser.parse_args()
    states = list(fixed())
    for k in range(args.through+1):
        states.extend([family('A', k), family('B', k)])
    for st in states:
        st.verify_cycles()
    possible = list(product((1, 2, 4), range(args.vertices)))
    total = 0
    cycles_checked = 0
    for mask in range(1 << len(possible)):
        joins = [edge for n, edge in enumerate(possible) if mask >> n & 1]
        for st in states:
            cols, cycles = st.test_complex(joins)
            survive = predicted(st, joins)
            for prime in args.primes:
                basis = {}
                for col in cols:
                    grow(basis, col, prime)
                for key in sorted(cycles, key=lambda k: k in survive):
                    independent = grow(basis, cycles[key], prime)
                    assert independent == (key in survive), (
                        st.name, joins, key, prime, survive)
                    cycles_checked += 1
                total += 1
    print(f'{len(states)} states, {1 << len(possible)} joining sets, '
          f'primes {args.primes}')
    print(f'{total} matrix tests and {cycles_checked} cycle tests passed.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    main()
