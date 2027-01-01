"""Signed actions on a matching complex via direct simplicial Morse reduction.
No state transitions, seam decompositions, or rank formulas used.
"""

from time import perf_counter


def bits(n):
    while n:
        z = n & -n
        yield z
        n ^= z


def grid(n):
    # Two verticals, then the two outside horizontal edges, then the middle one.
    return [
        (3 * x + a, 3 * x + b)
        for x in range(n)
        for a, b in ((0, 1), (1, 2), (0, 3), (2, 5), (1, 4))
        if 3 * x + b < 3 * n
    ]


def combine(dest, src, factor=1):
    if factor:
        for key, value in src.items():
            a = dest.get(key, 0) + value * factor
            if a:
                dest[key] = a
            elif key in dest:
                del dest[key]


if hasattr(int, "bit_count"):
    countbits = int.bit_count
else:

    def countbits(mask):
        return bin(mask).count("1")


def sign(sigma, bit):
    return (-1) ** countbits(sigma & (bit - 1))


def boundaries(sigma):
    for bit in bits(sigma):
        yield sigma ^ bit, sign(sigma, bit)


class Morse:
    def __init__(self, n):
        self.n = n
        self.edges = grid(n)
        self.adj = {
            1 << i: sum(1 << j for j, b in enumerate(self.edges) if set(a) & set(b))
            for i, a in enumerate(self.edges)
        }
        self.initial = sum(self.adj)
        self.paths = {}
        self.critical = tuple(self.enumerate_critical(self.initial, 0))
        self.cache_project = {}
        self.cache_h = {}
        self.maps = {g: self.symmetry(g) for g in ("R", "C", "H")}

    def symmetry(self, g):
        def transform(i):
            x, y = divmod(i, 3)
            return (self.n - 1 - x if g != "R" else x) * 3 + (2 - y if g != "C" else y)

        return {
            1 << i: 1 << self.edges.index(tuple(sorted(map(transform, e))))
            for i, e in enumerate(self.edges)
        }

    def action(self, sigma, g):
        tau = 0
        sg = 1
        action = self.maps[g]
        for bit in bits(sigma):
            image = action[bit]
            sg *= (-1) ** countbits(tau & (-image))
            tau |= image
        return tau, sg

    def enumerate_critical(self, g, forced):
        if not g:
            yield forced
            return
        if g not in self.paths:
            p = g & -g
            neighbors = (self.adj[p] & g) ^ p
            remaining = g
            children = {}
            for b in bits(neighbors):
                children[b] = remaining & ~self.adj[b]
                remaining ^= b
            self.paths[g] = p, neighbors, children
        p, neighbors, children = self.paths[g]
        for b, r in children.items():
            yield from self.enumerate_critical(r, forced | b)

    def status(self, sigma):
        g = self.initial
        forced = 0
        while g:
            p, neighbors, children = self.paths[g]
            if sigma & p:
                return -1, forced
            b = sigma & neighbors
            if not b:
                return p, forced
            b &= -b
            forced |= b
            g = children[b]
        assert sigma == forced
        return 0, forced

    def project(self, sigma):
        value = self.cache_project.get(sigma)
        if value is not None:
            return value
        p, forced = self.status(sigma)
        if p < 0:
            return {}
        if not p:
            return {sigma: 1}
        tau = sigma | p
        out = {}
        s = -sign(tau, p)
        for b in bits(forced):
            combine(out, self.project(tau ^ b), s * sign(tau, b))
        self.cache_project[sigma] = out
        return out

    def homotopy(self, sigma):
        value = self.cache_h.get(sigma)
        if value is not None:
            return value
        p, forced = self.status(sigma)
        if p <= 0:
            return {}
        tau = sigma | p
        s = sign(tau, p)
        out = {tau: s}
        for b in bits(forced):
            combine(out, self.homotopy(tau ^ b), -s * sign(tau, b))
        self.cache_h[sigma] = out
        return out

    def lift(self, sigma):
        out = {sigma: 1}
        for f, sg in boundaries(sigma):
            combine(out, self.homotopy(f), -sg)
        return out

    def differential(self, sigma):
        out = {}
        for f, sg in boundaries(sigma):
            combine(out, self.project(f), sg)
        return out

    def matrices(self, verbose=False):
        start = perf_counter()
        D = {}
        A = {g: {} for g in self.maps}
        lifted = 0
        for i, c in enumerate(self.critical):
            if len(self.cache_h) > 35000:
                self.cache_h.clear()
            if len(self.cache_project) > 140000:
                self.cache_project.clear()
            D[c] = self.differential(c)
            z = self.lift(c)
            lifted += len(z)
            for g, columns in A.items():
                dst = {}
                for f, q in z.items():
                    b, s = self.action(f, g)
                    combine(dst, self.project(b), q * s)
                columns[c] = dst
            if verbose and i % 50 == 0:
                print(
                    self.n,
                    i,
                    len(self.critical),
                    lifted,
                    len(self.cache_h),
                    len(self.cache_project),
                    round(perf_counter() - start, 3),
                    flush=True,
                )
        return D, A


def apply(M, vector, mod=0):
    out = {}
    for column, scale in vector.items():
        combine(out, M[column], scale)
    if mod:
        out = {a: q % mod for a, q in out.items() if q % mod}
    return out


def reduce_col(v, basis, p, tags=None, vtag=None):
    v = {x: a % p for x, a in v.items() if a % p}
    while v:
        j = max(v)
        if j not in basis:
            scale = pow(v[j], -1, p)
            v = {x: (a * scale) % p for x, a in v.items()}
            basis[j] = v
            if tags is not None:
                tags[j] = {x: (a * scale) % p for x, a in vtag.items() if a % p}
            return v
        scale = -v[j]
        combine(v, basis[j], scale)
        v = {x: a % p for x, a in v.items() if a % p}
        if tags is not None:
            combine(vtag, tags[j], scale)
            for key in list(vtag):
                if vtag[key] % p:
                    vtag[key] %= p
                else:
                    del vtag[key]
    return None


def homology_basis(D, degree, p):
    # First use incoming differentials as a basis of boundaries.
    basis = {}
    for key, col in D.items():
        if countbits(key) == degree + 1:
            reduce_col(col, basis, p)
    tags = {k: {} for k in basis}
    columns = {}
    preimage = {}
    cycles = []
    for key, col in D.items():
        if countbits(key) != degree:
            continue
        u = {key: 1}
        if reduce_col(col, columns, p, preimage, u) is None:
            z = reduce_col(u, basis, p)
            if z is not None:
                tags[max(z)] = {len(cycles): 1}
                cycles.append(z)
    return basis, tags, cycles


def induced(A, basis, tags, cycles, p):
    M = {}
    for i, z in enumerate(cycles):
        coord = {}
        assert reduce_col(apply(A, z, p), basis, p, tags, coord) is None
        M[i] = {j: (-value) % p for j, value in coord.items()}
    return M


def check_representation(B, p):
    for i in B["R"]:
        for g in ("R", "C", "H"):
            assert apply(B[g], B[g][i], p) == {i: 1}
        assert apply(B["R"], B["C"][i], p) == B["H"][i]


def compute(n, verbose=False):
    start = perf_counter()
    m = Morse(n)
    D, A = m.matrices(verbose)
    m.cache_h.clear()
    m.cache_project.clear()
    for key, d in D.items():
        assert not apply(D, d)
        for g in A:
            assert apply(A[g], d) == apply(D, A[g][key])
    answer = {}
    # The large odd prime gives the ordinary trace since the ranks in
    # this test are <p/2 and the integral homology is free.
    for degree in sorted(set(map(countbits, D))):
        traces = {}
        for prime in (1000003, 2):
            basis, tags, cycles = homology_basis(D, degree, prime)
            B = {g: induced(A[g], basis, tags, cycles, prime) for g in A}
            check_representation(B, prime)
            if prime > 2:
                rank = len(cycles)
                assert rank < prime // 2
                for g, M in B.items():
                    t = sum(col.get(i, 0) for i, col in M.items())
                    traces[g] = (t + prime // 2) % prime - prime // 2
            else:
                assert len(cycles) == rank
                data = {}
                for g, M in B.items():
                    image = {}
                    for i, col in M.items():
                        v = col.copy()
                        combine(v, {i: 1})
                        reduce_col(v, image, 2)
                    data[g] = (traces[g], rank - 2 * len(image))
                if rank:
                    answer[degree - n] = [rank, data]
    if verbose:
        print(
            "n",
            n,
            "critical",
            len(m.critical),
            "elapsed",
            round(perf_counter() - start, 2),
            flush=True,
        )
    return answer


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without optimization to enable checks")
    import sys

    verbose = "-v" in sys.argv
    lengths = [int(s) for s in sys.argv[1:] if s != "-v"] or list(range(1, 11))
    # All computations above are independent. Only now load the claims for comparison.
    computed = {}
    for n in lengths:
        computed[n] = compute(n, verbose)
        print(n, computed[n], flush=True)
    from seam_check import predicted

    expected = predicted(max(lengths))
    for n in lengths:
        assert computed[n] == expected[n], (n, computed[n], expected[n])
    print("All direct signed actions and mod-two defects agree.")
