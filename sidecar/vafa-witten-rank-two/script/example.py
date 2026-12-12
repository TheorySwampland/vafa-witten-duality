"""Small independent arithmetic checks of the formulas. No geometric input is tested."""

from cmath import exp, log, pi
from itertools import product
from math import prod


def require(value, context):
    if not value:
        raise ArithmeticError(context)


def coefficients(limit=24):
    """Euler products in Z[u]/(u^(limit+1))."""
    one = [1] + [0] * limit

    def multiply(a, b):
        return [sum(a[i] * b[n-i] for i in range(n+1)) for n in range(limit+1)]

    def power(a, n):
        if n < 0:
            require(a[0] == 1, "nonunit")
            b = [1]
            for j in range(1, limit+1):
                b.append(-sum(a[i] * b[j-i] for i in range(1, j+1)))
            a, n = b, -n
        result = one
        while n:
            if n % 2:
                result = multiply(result, a)
            a, n = multiply(a, a), n // 2
        return result

    def euler(step):
        a = one.copy()
        for j in range(step, limit+1, step):
            for i in range(limit, j-1, -1):
                a[i] -= a[i-j]
        return a

    g = power(euler(2), -12)
    D = []
    for parity in (0, 1):
        theta = [0] * (limit+1)
        for m in range(-limit, limit+1):
            if m % 2 == parity and m*m <= limit:
                theta[m*m] += 1
        D.append(multiply(theta, power(euler(4), -2)))
    plus = [x+y for x, y in zip(*D)]
    minus = [x-y for x, y in zip(*D)]
    k3 = power(g, 2)
    require(k3[:9] == [1, 0, 24, 0, 324, 0, 3200, 0, 25650], "K3")
    for parity, v, expected in ((0, 1, -80), (1, 0, 8)):
        terms = [a-(-1)**parity*b for a, b in zip(power(plus, -5), power(minus, -5))]
        actual = 4 * multiply(power(g, 5), terms)[v]
        require(actual == expected, ("quintic", parity, actual))
    for k, t, eps in product(range(-3, 7), range(-3, 4), (0, 1)):
        def term(K, T):
            return multiply(power(plus, T-K), power(minus, -T))
        old = multiply(term(k, t), D[eps])
        split = [x+(-1)**eps*y for x, y in zip(term(k-1, t), term(k-1, t-1))]
        require(split == [2*x for x in old], ("blowup", k, t, eps))
    print("K3 and quintic coefficients, 140 blowup identities through u^%d" % limit)


def determinant(a):
    """Bareiss elimination, with exact division."""
    n, previous, sign = len(a), 1, 1
    for i in range(n-1):
        row = next((k for k in range(i, n) if a[k][i]), None)
        if row is None:
            return 0
        if row != i:
            a[i], a[row] = a[row], a[i]
            sign *= -1
        pivot = a[i][i]
        for j in range(i+1, n):
            for k in range(i+1, n):
                value = a[j][k]*pivot - a[j][i]*a[i][k]
                a[j][k], remainder = divmod(value, previous)
                require(remainder == 0, "inexact determinant")
        previous = pivot
    return sign * a[-1][-1]


def exceptional():
    """Compute D.5 and use the Pieri expansion in place of the exterior power."""
    pieri = [(1, [4]), (3, [3, 1]), (2, [2, 2]), (3, [2, 1, 1]), (1, [1]*4)]
    count = 0
    for m, q, v in product(range(1, 8), (-2, 1, 2, 3), (-3, 0, 1, 5)):
        # Inverse Chern series from D.4. v here denotes u_2.
        b = [1]
        for d in range(1, 4*m+5):
            b.append((-v*b[d-2] if d >= 2 else 0)
                     + q*sum(b[i]*b[d-4-i] for i in range(d-3)))

        def value(j, shape):
            if len(shape) > j:
                return 0
            shape = shape + [0]*(j-len(shape))
            return determinant([
                [-q*b[d] if (d := j-i+shape[i]+l-2) >= 0 else 0 for l in range(j)]
                for i in range(j)
            ])

        require(value(2*m-1, [1]) == -q**(m*m), ("first moment", m, q, v))
        fourth = sum(c*value(2*m, shape) for c, shape in pieri)
        require(fourth == -2*q**(m*m+m+1), ("fourth moment", m, q, v))
        count += 2
    print(f"{count} exact exceptional moment checks")


def analytic():
    """Direct q-products on small formal odd lattices, including half-integral weight."""
    def eta(t):
        return exp(pi*1j*t/12) * prod(1-exp(2*pi*1j*t*j) for j in range(1, 65))

    def summands(t, h, k):
        B = [sum(exp(pi*1j*t*n*n/2) for n in range(-26+r, 27, 2))/eta(t)**2
             for r in (0, 1)]
        height_v = (-1)**h * 2**(-h) * eta(2*t)**(-12*h)
        height_a = 2**(1+k-h) * eta(t/2)**(-12*h)
        return height_v, height_a, B[0], B[1], sum(B), B[0]-B[1]

    worst = 0
    tested = 0
    # These lattices calibrate the analytic transformation only. They need no
    # realization by an algebraic surface. K is characteristic and K^2=12h-e.
    for positive, negative in product(((3,3,1), (3,3,3,1,1)), (0, 1, 2)):
        h = (len(positive)+1)//2
        b = len(positive)+negative
        e = b+2
        k = 12*h-e
        require(sum(a*a for a in positive)-negative == k, "characteristic square")
        base = (1 << len(positive))-1
        sectors = range(1 << b)
        weights = [(a << len(positive), -a.bit_count(), 1) for a in range(1 << negative)]
        weights += [(a | base, k+negative+t, (-1)**h) for a, t, _ in weights]

        def character(a, w):
            return (-1)**((a & w).bit_count())

        def vector(t):
            height, amp, x, y, p, n = summands(t, h, k)
            _, amp_t, _, _, p_t, n_t = summands(t+1, h, k)
            out = []
            for w in sectors:
                square = (w & base).bit_count() - (w & ~base).bit_count()
                inv = exp(2*pi*1j*(e/12+square/4))
                out.append(sum(
                    (height*s*x**(a-k)*y**(-a) if label == w else 0)
                    + character(label,w)*s*(
                        amp*p**(a-k)*n**(-a) + inv*amp_t*p_t**(a-k)*n_t**(-a)
                    ) for label, a, s in weights))
            return out

        for tau in (0.17+1.13j, -0.26+0.91j):
            orig, dual = vector(tau), vector(-1/tau)
            factor = (-1)**h * exp(-e/2*log(2*tau/1j))
            # Use the absolute sum in the denominator, also for cancelling rows.
            norm = max(1., abs(factor)*sum(map(abs, orig)))
            for c in sectors:
                rhs = factor * sum(character(c,w)*orig[w] for w in sectors)
                worst = max(worst, abs(dual[c]/2 - rhs)/norm)
                tested += 1
    require(worst < 2e-11, ("normalized Fourier residual", worst))
    print(f"{tested} numerical Fourier rows, maximum scaled error {worst:.3g}")


if __name__ == "__main__":
    coefficients()
    exceptional()
    analytic()
