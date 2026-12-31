"""Constants in the growing-deficit and sharp seam formulas.

Only rational arithmetic in Q(r), r^2=1-r. Run with Python 3.9+.
"""

from fractions import Fraction as F
from dataclasses import dataclass
from check_four_row_returns import TABLE, require


@dataclass(frozen=True)
class Quad:
    a: F
    b: F = F(0)

    def __add__(self, other):
        if not isinstance(other, Quad):
            other = Quad(other)
        return Quad(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if not isinstance(other, Quad):
            other = Quad(other)
        a, b = self.a, self.b
        c, d = other.a, other.b
        return Quad(a * c + b * d, a * d + b * c - b * d)

    __rmul__ = __mul__

    def inverse(self):
        a, b = self.a, self.b
        return Quad(a - b, -b) * F(1, a * a - a * b - b * b)

    def __truediv__(self, other):
        if not isinstance(other, Quad):
            other = Quad(other)
        return self * other.inverse()

    def __rtruediv__(self, other):
        return other * self.inverse()

    def __pow__(self, n):
        require(isinstance(n, int) and n >= 0, "power")
        out = Quad(1)
        for _ in range(n):
            out = out * self
        return out


r = Quad(0, 1)
sqrt5 = 1 + 2 * r
q = 1 + r * r
gamma = 20 + 11 * sqrt5


def polynomial(c):
    value, deriv = Quad(0), Quad(0)
    for v in reversed(c):
        value, deriv = r * value + v, r * deriv + value
    return value, deriv


def ratio(c, b):
    a, da = polynomial(c)
    v, dv = polynomial(b)
    return a / v, (da - a * dv / v) / v


def actual():
    a, da = ratio([1, 7, 21, 64, 60, 11, -2], [1, 0, -1])
    # (1-z)^3 (1+z)^2 = (1-z)(1-z^2)^2
    a2, da2 = ratio(
        [0, 6, 58, 306, 1380, 3839, 4259, -3772, -8986, -2017, 2265, 246, -282, 80, 26],
        [1, -1, -2, 2, 1, -1],
    )
    require(a2 == a * a, "cancellation")
    b = (da2 - 2 * a * da) / (-1 - 2 * r)
    return a, da, b


def guaranteed():
    def at(i, j, d):
        e = TABLE[i][j][d]
        require(all(h >= d and (h - d) % 2 == 0 for h, c in e), "grading", i, j, d)
        return polynomial([sum(c for h, c in e if h == 2 * k + d) for k in range(6)])

    # Derivative of the cost-one return, through D or direct.
    w, dw = at(0, 0, 1)
    a, da = at(0, 1, 0)
    b, db = at(1, 0, 1)
    c, dc = at(1, 1, 0)
    w += a * b / (1 - c)
    dw += (da * b + a * db) / (1 - c) + a * b * dc / (1 - c) ** 2

    def val(i, j, d):
        return at(i, j, d)[0]

    def solve(y):
        # Upper triangular auxiliary I-R0. Indices 1,2 are D,E.
        require(val(2, 1, 0) == Quad(0), "triangular")
        t = y[2] / (1 - val(2, 2, 0))
        return {1: (y[1] + val(1, 2, 0) * t) / (1 - c), 2: t}

    u = (1, 2)
    x = solve({i: val(i, 0, 1) for i in u})
    y = solve({i: val(i, 0, 2) + sum(val(i, j, 1) * x[j] for j in u) for i in u})
    w2 = val(0, 0, 2) + sum(val(0, i, 1) * x[i] + val(0, i, 0) * y[i] for i in u)
    return w, dw, w2


def curvature(triple):
    a, da, b = triple
    require(a == q * gamma, "linear term")
    return F(1, 2) + (r * r * gamma**2 - r * gamma * da + b) / (q * gamma**2)


def verify():
    require(sqrt5**2 == Quad(5) and r * r + r == Quad(1), "field")
    a = actual()
    g = guaranteed()
    require(a[2] == (3875 + 141 * sqrt5) / 2, "true quadratic term")
    require(g[2] == (1691 + 403 * sqrt5) / 2, "guaranteed quadratic term")
    x = curvature(a)
    y = curvature(g)
    require(x == (179743 - 98832 * sqrt5) / 16810, "kappa")
    require(y == F(45743, 16810) - 113301 * sqrt5 / 42025, "kappa_c")
    require(
        x - y == F(13400, 1681) - 133779 * sqrt5 / 42025
        and (13400 * 25) ** 2 > 5 * 133779**2,
        "positive gap",
    )
    print("In the basis 1,r the two curvatures and their difference are")
    print(x, y, x - y)
    # Simple residue of the exact deficit-one boundary loss.
    loss = ratio([1, 8, 24, 47, 27, 1], [1, 0, -1])[0]
    require(loss == (33 + 29 * sqrt5) / 2, "one-end residue")
    print("The maximal top loss residue is", loss)


if __name__ == "__main__":
    verify()
