"""Quartic K3 (Picard lattice Z H, H^2 = 4), r = 2: test the 15 ways of omitting some of
(A) 1/r in SU(r) series, (B) q^a in SU(r) series, (C) q^a in algebraic sectors,
(D) q^a in non-algebraic sectors.   a = -1/r on K3.
Algebraic fluxes: 0 and [H].  Algebraic c_1 mod 2: 0 or H.
"""
import itertools, sys
from pathlib import Path
import mpmath as mp
sys.path.insert(0, str(Path(__file__).resolve().parent))
from k3_check import BLOCKS, SIZES, qf, bil, Zw, ZSU

mp.mp.dps = 30
r = 2
Hvec = [[1, 2]] + [[0]*n for n in SIZES[1:]]      # H = e + 2f in first U, H^2 = 4
assert sum(qf(G, h) for G, h in zip(BLOCKS, Hvec)) == 4


def dist(c):
    """D[(k, l, tag)]: tag 0 = zero flux, 1 = [H], 2 = other (non-algebraic)."""
    D = {}
    # enumerate per block, track whether block vector is zero / equals H mod 2
    per = []
    for bi, (G, cb) in enumerate(zip(BLOCKS, c)):
        d = {}
        hb = tuple(x % r for x in Hvec[bi])
        for w in itertools.product(range(r), repeat=len(G)):
            k = qf(G, w) % (2*r); l = bil(G, cb, w) % r
            iz = int(all(x == 0 for x in w)); ih = int(tuple(w) == hb)
            d[(k, l, iz, ih)] = d.get((k, l, iz, ih), 0) + 1
        per.append(d)
    D = {(0, 0, 1, 1): 1}
    for d in per:
        N = {}
        for (k1, l1, z1, h1), n1 in D.items():
            for (k2, l2, z2, h2), n2 in d.items():
                key = ((k1+k2) % (2*r), (l1+l2) % r, z1*z2, h1*h2)
                N[key] = N.get(key, 0) + n1*n2
        D = N
    out = {}
    for (k, l, z, h), n in D.items():
        tag = 0 if z else (1 if h else 2)
        out[(k, l, tag)] = out.get((k, l, tag), 0) + n
    return out


zero = [[0]*n for n in SIZES]
cases = {"0": (zero, 0, True), "H": (Hvec, 4, False)}
taus = [mp.mpc(0, 1.3), mp.mpc(0.31, 1.1), mp.mpc(-0.47, 0.83)]
a = -mp.mpf(1)/r
qpow = lambda tau, e: mp.exp(2j*mp.pi*tau*e)

worst_over_subsets = None
for A, B, C, Dd in itertools.product((0, 1), repeat=4):
    maxdev = 0
    for name, (c, c2, ciz) in cases.items():
        D = dist(c)
        assert sum(n for (k, l, t), n in D.items() if t == 0) == 1
        assert sum(n for (k, l, t), n in D.items() if t == 1) == 1
        for tau in taus:
            tp = -1/tau
            lhs = ZSU(r, tp, c2, ciz) * (r if A else 1) * (qpow(tp, -a) if B else 1)
            rhs = 0
            for (k, l, t), n in D.items():
                z = Zw(r, tau, k, t == 0)
                if t in (0, 1) and C:
                    z *= qpow(tau, -a)
                if t == 2 and Dd:
                    z *= qpow(tau, -a)
                rhs += n*mp.exp(2j*mp.pi*l/r)*z
            rhs *= (r*tau/1j)**(-12)
            maxdev = max(maxdev, abs(lhs/rhs - 1))
    omitted = "".join(x for x, f in zip("ABCD", (A, B, C, Dd)) if f) or "none"
    print(f"omit {omitted:5s}: max |LHS/RHS - 1| over c in {{0,H}}, 3 tau = {mp.nstr(maxdev, 6)}")
