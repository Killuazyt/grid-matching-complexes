"""Exact polynomial checks, signed counts and an independent matching recursion."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from math import comb, prod

from grid import step, predict
from ten import edges

if not __debug__:
    raise RuntimeError("Run without -O")


class Poly(tuple):
    def __new__(cls, data):
        a = [data] if isinstance(data, int) else list(data)
        while a and not a[-1]:
            a.pop()
        return super().__new__(cls, a)

    def at(self, k):
        return self[k] if 0 <= k < len(self) else 0

    def __add__(self, other):
        b = Poly(other)
        return Poly(self.at(i)+b.at(i) for i in range(max(len(self), len(b))))

    __radd__ = __add__

    def __neg__(self):
        return Poly(-v for v in self)

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = Poly(other)
        c = [0]*(len(self)+len(b))
        for i, u in enumerate(self):
            for j, v in enumerate(b):
                c[i+j] += u*v
        return Poly(c)

    __rmul__ = __mul__

    def __pow__(self, k):
        assert k >= 0
        return prod([self]*k, start=Poly(1))


x = Poly([0, 1])
L = (1-x)*(1-x**3)
P = L*(1+x**2)*(1-2*x+x**2+3*x**4-3*x**5+x**6+x**7+2*x**8)
Q = L**3*(1-x-x**3)
R = 2*x**10*(1+x+x**2+4*x**3+5*x**4+3*x**5+x**6)
denom = 1-2*x-2*x**3+4*x**4+2*x**5+x**6


def quotient(numerator, denominator, limit):
    assert denominator[0] == 1
    a = []
    for n in range(limit+1):
        a.append(numerator.at(n)-sum(denominator[j]*a[n-j]
                 for j in range(1, min(n+1, len(denominator)))))
    return a


def det(M):
    out = Poly(0)
    for p in permutations(range(len(M))):
        inversions = sum(i > j for h, i in enumerate(p) for j in p[h+1:])
        out += (-1)**inversions * prod(M[k][i] for k, i in enumerate(p))
    return out


def match(n):
    graph = [0]*(3*n)
    for u, v in edges(n):
        graph[u] |= 1 << v
        graph[v] |= 1 << u

    @lru_cache(None)
    def delete(S):
        if not S:
            return Poly(1)
        i = (S & -S).bit_length()-1
        rem = S ^ (1 << i)
        out = delete(rem)
        neighbors = graph[i] & rem
        while neighbors:
            b = neighbors & -neighbors
            out += x*delete(rem ^ b)
            neighbors ^= b
        return out
    return delete((1 << (3*n))-1)


def signed():
    orbits = [[0], [1, 4], [2], [3, 6], [5], [7]]
    def weight(T, S):
        if S & T:
            return 0
        available = sum(1 for V in (3, 6) if not V & (S | T))
        return (-1)**(1+bin(T).count('1'))*(1-available)
    B = [[sum(weight(t[0], s) for s in S) for S in orbits] for t in orbits]
    assert B == [[1, 0, -1, -2, -1, -1], [0, 1, 1, 1, 0, 0], [1, 2, 0, 0, 1, 0],
                 [-1, -1, 0, 0, 0, 0], [-1, 0, -1, 0, 0, 0], [1, 0, 0, 0, 0, 0]]
    M = [[int(i == j) - x*a for j, a in enumerate(row)] for i, row in enumerate(B)]
    assert det(M) == denom and det([row[1:] for row in M[1:]]) == L
    e = [1, 0, 0, 0, 0, 0]
    values = []
    for n in range(21):
        values.append(e[0])
        m = match(n)
        assert sum(a*(-1)**(n+j) for j, a in enumerate(m)) == e[0]
        if n == 10:
            assert sum(m) == 47177097
        if n == 16:
            assert e == [1369, -5739, -5151, 1932, 1371, 1605]
        if n == 17:
            assert sum(m) == 16841658983944
        e = [sum(v*a for v, a in zip(row, e)) for row in B]
    assert values[:18] == [1, 1, 2, 5, 9, 16, 31, 55, 94, 163, 271, 432,
                           673, 993, 1346, 1605, 1369, -320]
    print("Signed counts n=0..20", values)
    return values


def identities():
    N = x+x**2
    B = N+1-x**3
    D = 1-x-x**3
    U = 1+x
    assert P == L**2*(L+x*B)*D + 2*x**2*L*N*(L*(1+x**2+x**3)+x**4*B)
    assert R == 2*x**8*N**2*(L+2*x*N)
    assert P*denom == L*(Q+R)
    assert P == L*(1+x**2)*(L*D+2*x**3*U*L+2*x**6*U)
    assert R == 2*x**10*U**2*(L+2*x**2*U)
    print("All elimination, Euler and binomial-generator polynomial identities agree.")


def H(a, k):
    return comb(a+k-1, k) if a else int(k == 0)


@lru_cache(None)
def T(j, h, q, c, r):
    if r < 0:
        return 0
    out = 0
    for i in range(j+1):
        for k in range((r-2*i)//4+1):
            m = 3*j+q+c+i+k
            for u in range(min(2*j+i+h, r-2*i-4*k)+1):
                for v in range((r-2*i-4*k-u)//3+1):
                    w = r-2*i-4*k-u-3*v
                    out += 2**i*comb(j, i)*H(j+c, k)*comb(2*j+i+h, u)*H(m, v)*H(m, w)
    return out


def counts(signed_values, limit=100):
    table = {3: (5, 0, 0), 7: (55, 0, 0), 9: (163, 0, 0), 10: (273, 2, 0),
             11: (444, 12, 0), 16: (4191, 2822, 0), 17: (6352, 6672, 0),
             20: (21394, 68696, 4)}
    b = [quotient(P*R**j, Q**(j+1), limit) for j in range(limit//10+2)]
    d = [quotient(R**j, Q**j, limit) for j in range(limit//10+2)]
    states = Counter({('O', 0, False, 0): 1})
    for n in range(limit+1):
        predicted = dict(predict(states))
        assert predicted == {n+j: col[n] for j, col in enumerate(b) if col[n]}
        assert all((v[n] > 0) == (10*j <= n) for j, v in enumerate(b))
        if n in table:
            assert tuple(col[n] for col in b[:3]) == table[n]
        if n < len(signed_values):
            assert sum((-1)**j*col[n] for j, col in enumerate(b)) == signed_values[n]
        if n <= 55:
            for j in range(n//10+2):
                r = n-10*j
                assert d[j][n] == 2**j*T(j, 0, 0, 0, r)
                rhs = sum(T(j, 0, 1, 0, r-e)+2*T(j, 1, 1, 1, r-e-3)
                          +2*T(j, 1, 2, 1, r-e-6) for e in (0, 2))
                assert b[j][n] == 2**j*rhs
        states = step(states)
    print("State sums versus rational ranks through", limit)
    print("Both normalized finite binomial formulas through 55, including empty ranges.")


if __name__ == "__main__":
    identities()
    counts(signed())
