"""Exact toric localization for Göttsche--Kool Definition 3.2 at y=1.

Run with uv run python, for example:
  uv run python research/vafa-witten-s-duality-2/work/gk-toric.py --case P --order 5

P,Q,R,S are P2 with (a,c)=(0,0),(0,H),(H,H),(H,2H).
T,U are P1xP1 with (a,c)=(0,0),(0,F).

The output stores each q coefficient as an exact Laurent polynomial in s.
No Appendix-A universal-series values or conjectural modular formula enter.

Conventions: u,v are physical tangent weights, so tautological monomials
have weights -i*u-j*v.  If d=c-2*a, the moving Ext weights are
d+N_{lambda,mu}+2*s and -d+N_{mu,lambda}-2*s.  The N weights are
the framed Ext arm-leg character; N_{lambda,lambda} is the Hilbert
tangent character.  After removing epsilon**(|lambda|-2*N), the
nonequivariant term is the coefficient of epsilon**(2*N-|lambda|).
See gk-toric.md for source, full integrand, and truncation justification.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
import itertools
import json
from pathlib import Path
import time


@lru_cache(None)
def partitions(n, maximum=None):
    if n == 0:
        return ((),)
    if maximum is None:
        maximum = n
    return tuple(
        (first,) + tail
        for first in range(min(n, maximum), 0, -1)
        for tail in partitions(n - first, first)
    )


def allocations(n, count):
    if count == 1:
        yield (n,)
        return
    for first in range(n + 1):
        for tail in allocations(n - first, count - 1):
            yield (first,) + tail


def multiply(left, right, degree):
    answer = {}
    for (i, p), a in left.items():
        for (j, q), b in right.items():
            if i + j <= degree:
                key = (i + j, p + q)
                answer[key] = answer.get(key, 0) + a * b
    return {key: value for key, value in answer.items() if value}


@lru_cache(None)
def ratio_factor(k, weight, degree):
    # (1 + k*s + epsilon*weight)/(k*s + epsilon*weight)
    answer = {(0, 0): Fraction(1), (0, -1): Fraction(1, k)}
    for i in range(1, degree + 1):
        value = Fraction((-weight) ** i, k ** (i + 1))
        if value:
            answer[(i, -i - 1)] = value
    return answer


def cells(partition):
    return ((i, j) for i, width in enumerate(partition) for j in range(width))


@lru_cache(None)
def ext_weights(left, right, u, v):
    # Character of the framed Ext bundle, with physical tangent weights u,v.
    answer = []
    for i, j in cells(left):
        arm = left[i] - j - 1
        leg = sum(width > j for width in right) - i - 1
        answer.append(-leg * u + (arm + 1) * v)
    for i, j in cells(right):
        arm = right[i] - j - 1
        leg = sum(width > j for width in left) - i - 1
        answer.append((leg + 1) * u - arm * v)
    return tuple(answer)


def charts(case):
    if case in "PQRS":
        a, c = {"P": (0, 0), "Q": (0, 1), "R": (1, 1), "S": (1, 2)}[case]
        homogeneous = (0, 1, 7)
        return tuple(
            tuple(homogeneous[j] - homogeneous[i] for j in range(3) if j != i)
            + (-a * homogeneous[i], -c * homogeneous[i])
            for i in range(3)
        )
    if case in "TU":
        c = int(case == "U")
        return (
            (1, 7, 0, 0),
            (-1, 7, 0, -c),
            (1, -7, 0, 0),
            (-1, -7, 0, -c),
        )
    raise ValueError(case)


def fixed_contribution(lambdas, mus, patch, total):
    first_size = sum(sum(part) for part in lambdas)
    degree = 2 * total - first_size
    prefactor = Fraction(1)
    tangent = []
    plus = []
    minus = []
    second_tautological = []
    for lam, mu, (u, v, a, c) in zip(lambdas, mus, patch):
        for i, j in cells(lam):
            numerator = a - i * u - j * v
            if numerator == 0:
                return {}
            prefactor *= numerator
        for part in (lam, mu):
            tangent.extend(ext_weights(part, part, u, v))
        d = c - 2 * a
        plus.extend(d + weight for weight in ext_weights(lam, mu, u, v))
        minus.extend(-d + weight for weight in ext_weights(mu, lam, u, v))
        second_tautological.extend(c - a - i * u - j * v for i, j in cells(mu))
    for weight in tangent:
        if weight == 0:
            raise ValueError("Non-generic torus specialization")
        prefactor /= weight

    polynomial = {(0, 0): Fraction(1)}
    for weight in tangent:
        polynomial = multiply(polynomial, {(0, 0): Fraction(1), (1, 0): Fraction(weight)}, degree)
    for weight in second_tautological:
        factor = {(0, 1): Fraction(2)}
        if weight:
            factor[(1, 0)] = Fraction(weight)
        polynomial = multiply(polynomial, factor, degree)
    for k, weights in ((2, plus), (-2, minus)):
        for weight in weights:
            polynomial = multiply(polynomial, ratio_factor(k, weight, degree), degree)
    return {
        power: prefactor * value
        for (epsilon_degree, power), value in polynomial.items()
        if epsilon_degree == degree
    }


def coefficient(case, total):
    patch = charts(case)
    count = len(patch)
    answer = {}
    visited = 0
    # For a=0 the Euler class of O^[n1] vanishes identically if n1>0.
    single = all(a == 0 for u, v, a, c in patch)
    dimension = count if single else 2 * count
    for sizes in allocations(total, dimension):
        for objects in itertools.product(*(partitions(n) for n in sizes)):
            if single:
                lam = ((),) * count
                mu = objects
            else:
                lam, mu = objects[:count], objects[count:]
            visited += 1
            term = fixed_contribution(lam, mu, patch, total)
            for power, value in term.items():
                answer[power] = answer.get(power, Fraction(0)) + value
    return {p: v for p, v in answer.items() if v}, visited


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", choices=list("PQRSTU"), required=True)
    parser.add_argument("--order", type=int, default=4)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = {"case": args.case, "order": args.order, "coefficient": {}}
    started = time.monotonic()
    for total in range(args.order + 1):
        values, visited = coefficient(args.case, total)
        output["coefficient"][str(total)] = {str(p): str(v) for p, v in sorted(values.items())}
        print(
            f"{args.case} q^{total}: {visited} fixed configurations, "
            f"{len(values)} Laurent terms, elapsed {time.monotonic() - started:.2f}s",
            flush=True,
        )
    if args.output:
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    else:
        print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
