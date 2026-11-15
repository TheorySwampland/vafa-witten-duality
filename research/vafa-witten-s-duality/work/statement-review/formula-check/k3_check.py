"""Independent K3 normalization test for the prime-rank Vafa-Witten S-duality statement.

Lattice: H^2(K3,Z) = U^3 + E8(-1)^2.  Flux sums are computed by brute force per
orthogonal summand (exact integers), then multiplied.
"""
import itertools, cmath, math
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 40

U = [[0, 1], [1, 0]]
# E8 Cartan matrix (Bourbaki), negated
E8 = [[0]*8 for _ in range(8)]
for i in range(8):
    E8[i][i] = 2
edges = [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)]
for a, b in edges:
    E8[a][b] = E8[b][a] = -1
E8m = [[-x for x in row] for row in E8]
# sanity: det E8 = 1
detE8 = mp.det(mp.matrix(E8))
assert abs(detE8 - 1) < 1e-20, detE8

BLOCKS = [U, U, U, E8m, E8m]
SIZES = [2, 2, 2, 8, 8]


def qf(G, v):
    n = len(v)
    return sum(G[i][j]*v[i]*v[j] for i in range(n) for j in range(n))


def bil(G, v, w):
    n = len(v)
    return sum(G[i][j]*v[i]*w[j] for i in range(n) for j in range(n))


def block_dist(G, r, cblk):
    """D[(k,l,z)] = #{w in (Z/r)^n : w^2 = k mod 2r, c.w = l mod r, z = [w==0]}"""
    n = len(G)
    D = {}
    for w in itertools.product(range(r), repeat=n):
        k = qf(G, w) % (2*r)
        l = bil(G, cblk, w) % r
        z = int(all(x == 0 for x in w))
        D[(k, l, z)] = D.get((k, l, z), 0) + 1
    return D


def convolve(D1, D2, r):
    D = {}
    for (k1, l1, z1), n1 in D1.items():
        for (k2, l2, z2), n2 in D2.items():
            key = ((k1+k2) % (2*r), (l1+l2) % r, z1*z2)
            D[key] = D.get(key, 0) + n1*n2
    return D


def full_dist(r, c):
    """c is a list of block vectors."""
    D = {(0, 0, 1): 1}
    for G, cb in zip(BLOCKS, c):
        D = convolve(D, block_dist(G, r, cb), r)
    return D


def Delta(tau):
    q = mp.exp(2j*mp.pi*tau)
    return q*mp.qp(q)**24


def Zw(r, tau, w2, is_zero):
    """Jiang-Kool Theorem 1.4."""
    s = 0
    if is_zero:
        s += mp.mpf(1)/r**2/Delta(r*tau)
    for j in range(r):
        s += mp.exp(-1j*mp.pi*j*w2/r)/Delta((tau+j)/r)/r
    return s


def ZSU(r, tau, c2, c_is_zero):
    """Jiang-Kool eq (16) = r^{-1} Z_{c mod r}."""
    return Zw(r, tau, c2, c_is_zero)/r


def zero_c():
    return [[0]*n for n in SIZES]


def test(r, c, label):
    c2 = sum(qf(G, cb) for G, cb in zip(BLOCKS, c))
    c_is_zero = all(x % r == 0 for cb in c for x in cb)
    D = full_dist(r, c)
    assert sum(D.values()) == r**22
    # flux sums
    S0 = sum(n*cmath.exp(2j*cmath.pi*l/r) for (k, l, z), n in D.items())
    print(f"[r={r}, c={label}, c^2={c2}, c=0 mod r: {c_is_zero}]")
    print("  sum_w e^{2pi i c.w/r} / r^22 =", complex(round((S0/r**22).real, 12), round((S0/r**22).imag, 12)))
    for j in range(1, r):
        nj = next(n for n in range(1, r) if (j*n) % r == r-1)
        Sj = sum(n*cmath.exp(2j*cmath.pi*l/r)*cmath.exp(-1j*cmath.pi*j*k/r) for (k, l, z), n in D.items())
        pred = r**11*cmath.exp(-1j*cmath.pi*nj*c2/r)
        print(f"  j={j}: flux sum / (r^11 e^(-pi i n_j c^2/r)) =", complex(round((Sj/pred).real, 10), round((Sj/pred).imag, 10)))
    for tau in [mp.mpc(0, 1.3), mp.mpc(0.31, 1.1), mp.mpc(-0.47, 0.83)]:
        lhs = ZSU(r, -1/tau, c2, c_is_zero)
        rhs_sum = 0
        for (k, l, z), n in D.items():
            rhs_sum += n*mp.exp(2j*mp.pi*l/r)*Zw(r, tau, k, bool(z))
        ratio = lhs/rhs_sum
        w12 = (r*tau/1j)**(-12)
        w11 = mp.mpf(r)**(-11)*tau**(-12)
        print(f"  tau={complex(tau)}: |LHS/RHSsum / (r tau/i)^-12 - 1| = {mp.nstr(abs(ratio/w12-1), 5)};"
              f"  LHS/RHSsum / (r^-11 tau^-12) = {mp.nstr(ratio/w11, 12)}")


def series_check(r):
    """Check that q^a * sum_n e(Hilb^{vd/2}) q^{vd/2r} (a=-1/r) reproduces Theorem 1.4 closed form
    for a class with xi^2 = x (nonzero flux), and what happens without q^a."""
    # Euler numbers of Hilb^m(K3): coefficients of prod (1-Q^n)^-24
    N = 400
    coeffs = [0]*(N+1)
    coeffs[0] = 1
    for n in range(1, N+1):
        for _ in range(24):
            for m in range(n, N+1):
                coeffs[m] += coeffs[m-n]
    tau = mp.mpc(0.21, 1.4)
    q = lambda e: mp.exp(2j*mp.pi*tau*e)
    for x in [0, 2, 4, -2]:
        s = 0
        # vd = 2 r n - (r-1) x - 2(r^2-1); m = vd/2 >= 0
        nmin = -200
        for n in range(nmin, 2000):
            vd = 2*r*n - (r-1)*x - 2*(r*r-1)
            m = vd//2
            if m < 0 or m > N:
                continue
            s += coeffs[m]*q(mp.mpf(vd)/(2*r))
        with_a = q(-mp.mpf(1)/r)*s
        closed = Zw(r, tau, x, False)
        print(f"  r={r}, xi^2={x}: |q^a*series/closed - 1| = {mp.nstr(abs(with_a/closed-1), 5)}; "
              f"|series(no q^a)/closed - 1| = {mp.nstr(abs(s/closed-1), 5)}")


if __name__ == "__main__":
    for r in (2, 3):
        c0 = zero_c()
        test(r, c0, "0")
        c1 = zero_c(); c1[0] = [1, 1]          # e+f in U: c^2 = 2
        test(r, c1, "e+f")
        c2 = zero_c(); c2[0] = [1, 0]          # e in U: c^2 = 0, c != 0 mod r
        test(r, c2, "e")
        c3 = zero_c(); c3[3] = [1, 0, 0, 0, 0, 0, 0, 0]; c3[1] = [1, 2]   # c^2 = -2 + 4 = 2
        test(r, c3, "alpha1 + (e2+2f2)")
        c4 = zero_c(); c4[3] = [1, 0, 0, 0, 0, 0, 0, 0]  # c^2=-2
        test(r, c4, "alpha1 (c^2=-2)")
    print("Series normalization check (non-algebraic sector, a=-1/r):")
    for r in (2, 3, 5):
        series_check(r)
