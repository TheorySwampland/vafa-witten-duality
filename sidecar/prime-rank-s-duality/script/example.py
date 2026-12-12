"""Finite checks for Sections 1, 4, 12 and 15. Python 3.10+ standard library.

These test coefficients and phases, not the geometric comparisons.
Run without optimization so every assertion is active.
"""

from fractions import Fraction as Q
from itertools import product


def quintic():
    # Five concurrent lines on the Fermat quintic. Adjunction gives L_i^2=-3.
    basis = [tuple(int(i == j) for j in range(5)) for i in range(5)]

    def intersection(a, b):
        return sum(a) * sum(b) - 4 * sum(x*y for x, y in zip(a, b))

    def total(*classes):
        return tuple(map(sum, zip(*classes)))

    hyperplane = total(*basis)
    divisors = [total(basis[i], basis[j]) for i, j in [(0, 1), (0, 2), (3, 4)]]
    c = total(*divisors)
    assert c == total(hyperplane, basis[0])
    h = k = 5
    assert intersection(hyperplane, hyperplane) == k
    for d in divisors:
        degree = intersection(hyperplane, d)
        square = intersection(d, d)
        assert (degree, square, h + Q(square-degree, 2)) == (2, -4, 2)
    x, y = intersection(c, c), intersection(c, hyperplane)
    n = Q(x - sum(intersection(d, d) for d in divisors), 2)
    assert (x, y, n) == (4, 6, 8)
    assert 6*n - 2*x - 8*h == 0
    assert (x % 3, y % 3) == (1, 0)
    assert -Q(h, 6) + Q(3*k, 24) == -Q(5, 24)
    # beta_12 = sin(pi/2)/sin(pi/6) = 2. All the characters are 1.
    weights = {(i, j): 2 if i != j else 1 for i, j in product(range(2), repeat=2)}
    base = sum(v for (i, j), v in weights.items() if (i+2*j) % 3 == 0)
    coeff = 3**(2-h+k) * sum((-1)**(h*(i+j)) * Q(base, v)**k
                              for (i, j), v in weights.items())
    assert (coeff, coeff/3) == (558, 186)
    print("Quintic at rank three. Flux coefficient 558, electric coefficient 186")


def projection(r):
    for k in range(-2*r-1, 2*r+2):
        residue = k % r
        delta = residue * (r-residue)
        assert (delta - (r-1)*k*k) % (2*r) == 0
        assert (-delta - k*(k+1) + (r+1)*k) % (2*r) == 0
        for y, n in product(range(-r, r+1), range(r+1)):
            h = n + 2
            shift = (r+1)*(y-n)
            assert shift + 2*(n-y) + (1-r)*(y-n) == 0
            # A common 2p in both squares cancels. The blowup subtracts k^2.
            test = -(r-1)*n - (r*r-1)*h
            actual = -(r-1)*(y-k*k) - (r*r-1)*h
            assert (actual - test - shift - delta) % (2*r) == 0
            assert test % 2 == 0
    # Ordered edge pairs in the one-instanton test at the end of Section 4.
    # The powers i-j of a primitive root visit every nonzero residue r times.
    sums = [sum((i-j) % r == a for i in range(r) for j in range(r) if i != j)
            for a in range(r)]
    assert sums == [0] + [r]*(r-1)
    assert (-1)**r * Q(-sums[1], r*r) == Q((-1)**(r+1), r)


def fourier(r):
    # On one hyperbolic plane Q(x,y)=xy. Store a sum of r-th roots of unity
    # by counting every exponent instead of evaluating complex numbers.
    # Constant vectors represent zero. The K3 check uses eleven such factors.
    rows = 0
    for a, b, j in product(range(r), repeat=3):
        count = [0]*r
        for x, y in product(range(r), repeat=2):
            count[(a*y + b*x - j*x*y) % r] += 1
        if j:
            expected = [r-1]*r
            expected[(a*b*pow(j, -1, r)) % r] += r
        elif a or b:
            expected = [r]*r
        else:
            expected = [r*r] + [0]*(r-1)
        assert count == expected
        rows += 1

    # Compare the three kinds of eta(-24) terms on the two sides, with
    # tau^(-12) removed. H_j = eta((tau+j)/r)^(-24), V = eta(r*tau)^(-24).
    weight = Q(1, r**12)
    assert Q(1, r**2) * Q(1, r**12) == weight * Q(1, r**2)   # V
    assert Q(1, r**3) * r**12 == weight * Q(r**22, r)       # H_0 at c=0
    for j in range(1, r):
        image = -pow(j, -1, r) % r
        for square_half in range(r):
            assert (-image*square_half - pow(j, -1, r)*square_half) % r == 0
            assert Q(1, r**2) == weight * Q(r**11, r)
    return rows


def main():
    if not __debug__:
        raise RuntimeError("Use a Python interpreter with assertions enabled")
    quintic()
    rows = 0
    for r in (2, 3, 5, 7, 11):
        projection(r)
        rows += fourier(r)
    print(f"{rows} exact hyperbolic-plane Fourier sums")
    print("K3 normalization, one-instanton sign and dimension residues at 2, 3, 5, 7, 11")


if __name__ == "__main__":
    main()
