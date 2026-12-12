"""Numerical cross-check of (14.6) on the imaginary axis.

Independent real root solves feed the two definitions in §1.3. The only
permutations allowed at the comparison step are products of paired switches.
Double precision arithmetic, no verified error bounds.
"""

from cmath import exp as cexp
from itertools import product
from math import exp, pi, log, sin, sqrt, prod


def theta(q, w):
    return prod((1-w*q**n)*(1-q**(n+1)/w) for n in range(48))


def bisect(function, left, right):
    sign = function(left)
    assert sign * function(right) < 0
    for _ in range(64):
        mid = (left+right)/2
        if function(mid)*sign > 0:
            left = mid
        else:
            right = mid
    return (left+right)/2


def cosets(r, t):
    """B_k at tau=i*t by summing the root lattice, independent of subset weights."""
    q = exp(-2*pi*t)
    eta = q**(1/24) * prod(1-q**j for j in range(1, 80))
    terms = [(d, exp(-pi*t*d*d)) for d in range(-10, 11)]
    sums = {0: 1.0}
    for _ in range(r):
        new = {}
        for s, value in sums.items():
            for d, term in terms:
                new[d+s] = new.get(d+s, 0.0) + term*value
        sums = new
    return [sums[k] * exp(pi*t*k*k/r) / eta**r for k in range(r)]


def positive(x):
    x = complex(x)
    assert x.real > 0 and abs(x.imag) <= 1e-9 * x.real, x
    return x.real


def subsets(r, singles, pairs, scale):
    indices = range(1, r)
    result = {}
    for bits in product((False, True), repeat=r-1):
        active = frozenset(i for i in indices if bits[i-1])
        value = prod(1/singles[i] for i in active)
        value *= prod(pairs[i, j] for i in active for j in indices if j not in active)
        result[active] = sqrt(value)
    zero = sum(x for key, x in result.items() if sum(key) % r == 0)
    return {key: scale*x/zero for key, x in result.items()}


def first(r, t):
    """Compute J_I(i/t) using P_i on the negative real axis."""
    q = exp(-2*pi/t)
    modulus = q**r

    def derivative(a):
        # Multiplicative logarithmic derivative at -a.
        return r*sum(a*modulus**n/(1+a*modulus**n)
                     - modulus**(n+1)/(a+modulus**(n+1)) for n in range(40))

    points = {}
    for i in range(1, (r+1)//2):
        def equation(x):
            return derivative(x) - derivative(q**i*x) - i
        root = bisect(equation, q**((r-i)/2), q**(-i/2))
        assert abs(equation(root)) < 2e-11
        points[i], points[r-i] = -root, -1/root
    other = {i: q**i*x for i, x in points.items()}
    singles = {i: (-x)**i*q**(-i*(r-i)/2) * (theta(modulus, other[i])/theta(modulus, x))**r
               for i, x in points.items()}
    pairs = {}
    for i, a in points.items():
        for j, b in points.items():
            if i == j:
                continue
            ratio = (q**(i*j/r)*theta(modulus, a/other[j])*theta(modulus, other[i]/b)
                     / (theta(modulus, a/b)*theta(modulus, other[i]/other[j])))
            pairs[i, j] = positive(ratio)
    return subsets(r, singles, pairs, cosets(r, 1/t)[0])


def second(r, t):
    """Compute the second-cusp amplitudes at i*t by the half-period equation."""
    u = exp(-pi*t/r)
    p = u*u

    def slope(x):
        return sum(u**n * sin(2*pi*n*x)/(1-p**n) for n in range(1, 100))

    points = {}
    for i in range(1, (r+1)//2):
        d = i/r

        def equation(x):
            return slope(x)-slope(x-d)
        root = bisect(equation, d, 0.5)
        assert abs(equation(root)) < 2e-11
        points[i] = u * cexp(2j*pi*root)
        points[r-i] = p/points[i]
    other = {i: cexp(-2j*pi*i/r)*x for i, x in points.items()}
    singles = {i: positive((theta(p, other[i])/theta(p, x))**r) for i, x in points.items()}
    pairs = {}
    for i, a in points.items():
        for j, b in points.items():
            if i == j:
                continue
            pairs[i, j] = positive(theta(p, a/other[j])*theta(p, other[i]/b)
                                   / (theta(p, a/b)*theta(p, other[i]/other[j])))
    return subsets(r, singles, pairs, exp(-pi*t*r/12)*sum(cosets(r, t)))


def switch(key, r, flags):
    result = set(key)
    for i, flag in enumerate(flags, start=1):
        if flag and ((i in key) == (r-i in key)):
            result.symmetric_difference_update((i, r-i))
    assert (sum(result)-sum(key)) % r == 0 and (len(result)-len(key)) % 2 == 0
    return frozenset(result)


def main():
    if not __debug__:
        raise RuntimeError("Use a Python interpreter with assertions enabled")
    for r in (3, 5, 7, 11):
        samples = [(t, first(r, t), second(r, t)) for t in (1.4, 2.2, 3.0)]
        # The same paired permutation must work on the whole list of samples.
        def error(flags):
            return max(abs(log(exp(-pi*t*r/12)*sqrt(r*t)*value / b[switch(key, r, flags)]))
                       for t, a, b in samples for key, value in a.items())
        best = min(error(f) for f in product((False, True), repeat=(r-1)//2))
        assert best < 2e-9, (r, best)
        print(f"r={r}   {len(samples)*2**(r-1)} cusp comparisons, max log error {best:.2g}")


if __name__ == "__main__":
    main()
