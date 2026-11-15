"""Check of the quartic-K3 rank-two counterexample to the literal Atlas #23 statement.

Exact inputs (Jiang-Kool, arXiv:2006.10368v2, Theorem 1.4 and eq. (SUK3)), r = 2, K3:
  Z_w      = delta_{w,0}/4 * D2 + (1/2) (D0 + (-1)^{w^2/2} D1)
  Z^SU_c   = delta_{c,0}/8 * D2 + (1/4) (D0 + (-1)^{c^2/2} D1)
with D2 = 1/Delta(2 tau), D0 = 1/Delta(tau/2), D1 = 1/Delta((tau+1)/2).
"""
from itertools import product
from mpmath import mp, mpf, mpc, exp, pi, qfrom, nstr

mp.dps = 50


def inv_delta(tau):
    q = exp(2j * pi * tau)
    prod, qn = mpc(1), q
    for _ in range(400):
        prod *= (1 - qn) ** 24
        qn *= q
    return 1 / (q * prod)


def sectors(tau):
    return inv_delta(2 * tau), inv_delta(tau / 2), inv_delta((tau + 1) / 2)


# 1. Count of the F_2 quadratic form w -> w^2/2 mod 2 on L/2L, L = U^3 + E8(-1)^2.
# U^3 gives 3 hyperbolic planes; E8/2E8 is the plus-type form in dimension 8,
# so L/2L is 11 hyperbolic planes: zeros = 2^21 + 2^10.
def count_hyperbolic(k):
    zeros = 0
    for v in product((0, 1), repeat=2 * k):
        if sum(v[2 * i] * v[2 * i + 1] for i in range(k)) % 2 == 0:
            zeros += 1
    return zeros

for k in (1, 2, 3, 4):
    assert count_hyperbolic(k) == 2 ** (2 * k - 1) + 2 ** (k - 1)
n_even = 2 ** 21 + 2 ** 10
n_odd = 2 ** 22 - n_even
print("even/odd classes:", n_even, n_odd)

# quartic K3, Pic = Z H, H^2 = 4: algebraic classes 0 and H, both even.
alg_even, alg_odd = 2, 0


def pieces(tau):
    D2, D0, D1 = sectors(tau)
    F_even = (D0 + D1) / 2          # w != 0, w^2/2 even
    F_odd = (D0 - D1) / 2
    F_zero = D2 / 4 + F_even
    A = F_zero + (alg_even - 1) * F_even + alg_odd * F_odd
    N = (n_even - alg_even) * F_even + (n_odd - alg_odd) * F_odd
    U0 = D2 / 8 + (D0 + D1) / 4     # SU(2), c_1 = 0, includes 1/r
    return A, N, U0, (D2, D0, D1)


def x(tau):                         # q^{-a_X} = q^{1/r}, r = 2, K3
    return exp(2j * pi * tau / 2)


tau = mpc(0, 1)
A, N, U0, (D2, D0, D1) = pieces(tau)
assert abs(A - (D2 / 4 + D0 + D1)) < mpf(10) ** -30 * abs(A)
assert abs(N - ((2 ** 21 - 1) * D0 + (2 ** 10 - 1) * D1)) < mpf(10) ** -30 * abs(N)
print("D2(i)/D0(i) =", nstr((D2 / D0).real, 20), "(2^12 =", 2 ** 12, ")")

# 2. Normalized identity at generic tau:  U0(-1/tau) = (2 tau / i)^{-12} (A + N)(tau)
for t in (mpc(0, 1), mpc("0.3", "0.8"), mpc("-0.41", "1.7")):
    A_, N_, _, _ = pieces(t)
    _, _, U_, _ = pieces(-1 / t)
    rhs = (2 * t / 1j) ** (-12) * (A_ + N_)
    print("normalized: tau =", nstr(t, 5), " rel.err =", nstr(abs(U_ - rhs) / abs(rhs), 5))

# 3. Literal reading used by the research unit (SU and algebraic sectors normalized).
lit = (A + x(tau) * N) / 2 ** 12
print("U0(i)                 =", nstr(U0.real, 25))
print("2^-12 P0(i)           =", nstr(((A + N) / 2 ** 12).real, 25))
print("2^-12 P0^literal(i)   =", nstr(lit.real, 25))
print("difference            =", nstr((U0 - lit).real, 25))
print("2^-12 (1-e^-pi) N(i)  =", nstr(((1 - exp(-pi)) * N / 2 ** 12).real, 25))

# 4. All readings of the normalizations that Section 5.2 leaves implicit.
#    SU series: with or without 1/r, with or without q^{a_X};
#    algebraic sectors: with or without q^{a_X};
#    non-algebraic sectors: literal, i.e. without q^{a_X}.
print("readings (keep 1/r in SU, keep q^a in SU, keep q^a in algebraic sectors): max rel. defect over three tau")
for keep_r, keep_su, keep_alg in product((True, False), repeat=3):
    worst = mpf(0)
    for t in (mpc(0, 1), mpc(0, 2), mpc("0.3", "0.8")):
        A_, N_, _, _ = pieces(t)
        _, _, U_, _ = pieces(-1 / t)
        lhs = U_ * (1 if keep_r else 2) * (1 if keep_su else x(-1 / t))
        rhs = (2 * t / 1j) ** (-12) * ((1 if keep_alg else x(t)) * A_ + x(t) * N_)
        worst = max(worst, abs(lhs - rhs) / max(abs(lhs), abs(rhs)))
    print(" ", keep_r, keep_su, keep_alg, nstr(worst, 6))

# 5. Same check with the non-algebraic sectors normalized: only JK's reading survives.
print("with q^a restored in the non-algebraic sectors:")
for keep_r, keep_su, keep_alg in product((True, False), repeat=3):
    worst = mpf(0)
    for t in (mpc(0, 1), mpc(0, 2), mpc("0.3", "0.8")):
        A_, N_, _, _ = pieces(t)
        _, _, U_, _ = pieces(-1 / t)
        lhs = U_ * (1 if keep_r else 2) * (1 if keep_su else x(-1 / t))
        rhs = (2 * t / 1j) ** (-12) * ((1 if keep_alg else x(t)) * A_ + N_)
        worst = max(worst, abs(lhs - rhs) / max(abs(lhs), abs(rhs)))
    print(" ", keep_r, keep_su, keep_alg, nstr(worst, 6))
