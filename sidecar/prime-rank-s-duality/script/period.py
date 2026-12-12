"""Rational checks of the two period variations and the blowup sums in Section 13.

The two calculations start respectively with the first-cusp theta equation
and the weights of partitions of size at most two. No period solver is needed.
All series in this test are taken modulo q^3 after removal of the initial power.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import comb, prod


class Jet(tuple):
    """Coefficients in Q[e,f]/(e^2,f^2), in the basis 1, e, f, ef."""

    def __new__(cls, a, b=0, c=0, d=0):
        if isinstance(a, cls):
            return a
        return tuple.__new__(cls, map(Q, (a, b, c, d)))

    def __neg__(self):
        return Jet(*(-x for x in self))

    def __add__(self, other):
        return Jet(*(x+y for x, y in zip(self, Jet(other))))

    __radd__ = __add__

    def __sub__(self, other):
        return self + -Jet(other)

    def __rsub__(self, other):
        return Jet(other) + -self

    def __mul__(self, other):
        a, b, c, d = self
        x, y, z, w = Jet(other)
        return Jet(a*x, a*y+b*x, a*z+c*x, a*w+b*z+c*y+d*x)

    __rmul__ = __mul__

    def inverse(self):
        a, b, c, d = self
        return Jet(1/a, -b/a**2, -c/a**2, 2*b*c/a**3 - d/a**2)

    def __truediv__(self, other):
        return self * Jet(other).inverse()

    def __rtruediv__(self, other):
        return Jet(other) * self.inverse()

    def __pow__(self, n):
        if n < 0:
            return self.inverse() ** (-n)
        if n == 0:
            return Jet(1)
        return prod([self]*n)

    def log_terms(self):
        # For q=e+f we have q^2=2ef and q^3=0.
        a, b, c, d = self
        assert b == c and a > 0
        return b/a, (d/a-b*c/a**2)/2


q = Jet(0, 1, 1)


def theta_variations(r):
    def theta(i, p):
        # theta_(q^r)(q^i p) to second order, for 0 <= i < r.
        return (1-q**i*p)*(1-q**(r-i)/p)

    points, log_terms = {}, {}
    for i in range(1, r):
        p = Jet(Q(-i, r-i))
        for _ in range(2):
            x, y = q**i*p, q**(r-i)/p
            slope = Q(i, r) - x/(1-x) + y/(1-y)
            p = -slope/(1-slope)
        points[i] = p
        factor = (-p)**i * (theta(i, p)/theta(0, p))**r
        assert factor[0] == Q(i**i*(r-i)**(r-i), r**r)
        log_terms[i] = factor.log_terms()
    for i, j in combinations(range(1, r), 2):
        a = points[i]/points[j]
        # Invert arguments of negative order before removing q^(-g_ij).
        factor = theta(j, 1/a)*theta(i, a)/theta(0, a)/theta(j-i, 1/a)
        assert factor[0] == Q(j*(r-i), r*(j-i))
        log_terms[i, j] = factor.log_terms()
    return log_terms


def local_variations(r, i, j):
    """Gap derivatives of [q,q^2]F at the arithmetic framing and mass one.

    Set g(d)=1-d^(-2), C_v(t)=product_(k!=v) g(a_v-a_k+t), and let A_vk
    omit k from C_v(0). Only differences occur, so the mean shift cancels.

    In -s^2 log Z(s,-s) the linear coefficient tends to sum C_v(0).
    At order two the same-color diagrams contribute
      g(s)g(2s) C_v(0) (C_v(s)+C_v(-s))
    before the log subtraction. For colors v,k the factor is
      g(s)^2 A_vk A_kv g(d+s)g(d-s).
    Subtract half the square of the one-box sum and take minus the s^(-2)
    coefficient. This gives the two terms of F2 below, without division
    by factors g(1) or g(-1) that vanish at the chosen framing.
    """
    colors = range(r)
    framing = [Jet(v, v >= i, v >= j) for v in colors]
    g, first, second = {}, {}, {}
    for v in colors:
        for k in colors:
            if v == k:
                continue
            inv = (framing[v]-framing[k]).inverse()
            g[v, k] = 1-inv**2
            first[v, k] = 2*inv**3
            second[v, k] = -6*inv**4

    c, omit, c_second = {}, {}, {}
    for v in colors:
        rest = set(colors)-{v}
        c[v] = prod(g[v, k] for k in rest)
        c_second[v] = Jet(0)
        for k in rest:
            omit[v, k] = prod(g[v, t] for t in rest-{k})
            c_second[v] += second[v, k]*omit[v, k]
        for k, t in combinations(rest, 2):
            remaining = prod(g[v, m] for m in rest-{k, t})
            c_second[v] += 2*first[v, k]*first[v, t]*remaining
    f1 = sum(c.values())
    f2 = sum(Q(3, 2)*c[v]**2 - c[v]*c_second[v]/4 for v in colors)
    f2 -= sum(omit[v, k]*omit[k, v]*(g[v, k]*second[v, k]-first[v, k]**2)
              for v, k in combinations(colors, 2))
    return tuple((f1[k], f2[k]) for k in (1, 2, 3))


def coset_theta(r):
    # At sum l the excess over the minimal exponent is sum d(d-1)/2.
    counts = {(0, 0): 1}
    for _ in range(r):
        new = {}
        for (total, degree), count in counts.items():
            for d in (-1, 0, 1, 2):
                index = (total+d, degree+d*(d-1)//2)
                if index[1] <= 2:
                    new[index] = new.get(index, 0) + count
        counts = new
    return [sum(q**i * counts.get((l, i), 0) for i in range(3)) for l in range(r)]


def check_subsets(r, logs):
    sums = [Jet(0) for _ in range(r)]
    leaders = [[] for _ in range(r)]
    for mask in range(1 << (r-1)):
        subset = {v+1 for v in range(r-1) if (mask >> v) & 1}
        residue = sum(subset) % r
        square = sum(min(i, j)*(r-max(i, j)) for i in subset for j in subset)
        delta = residue*(r-residue)
        order = Q(square-delta, 2*r)
        assert order.denominator == 1 and order >= 0
        if order == 0:
            leaders[residue].append(subset)
        if order > 2:
            continue
        initial = prod(comb(r, i) for i in subset)
        initial *= prod(Q(r*(j-i), j*(r-i)) for i, j in combinations(sorted(subset), 2))
        cut = [(i, j) for i, j in combinations(range(1, r), 2)
               if (i in subset) != (j in subset)]
        b, c = [Q(sum(logs[edge][d] for edge in cut)-sum(logs[i][d] for i in subset), 2)
                for d in (0, 1)]
        sums[residue] += q**int(order) * Jet(initial, initial*b, initial*b, initial*(b*b+2*c))
    assert leaders == [[set()]] + [[{i}] for i in range(1, r)]
    theta = coset_theta(r)
    for i in range(r):
        assert sums[i]/sums[0] == theta[i]/theta[0]


def main():
    if not __debug__:
        raise RuntimeError("Use a Python interpreter with assertions enabled")
    for r in (3, 5, 7):
        logs = theta_variations(r)
        for i, j in combinations(range(1, r), 2):
            assert local_variations(r, i, j) == (logs[i], logs[j], logs[i, j]), (r, i, j)
        check_subsets(r, logs)
        print(f"r={r}   {len(logs)} gap derivatives, {r} theta sums through relative q^2")


if __name__ == "__main__":
    main()
