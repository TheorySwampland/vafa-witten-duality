"""Diagnostic for an unresolved Appendix-A identification discrepancy.

The B-series below transcribe GK1703.07196v4 Appendix A.  The proposed
change of basis matches degree one but fails higher-degree checks.
Neither printed output is asserted to be a geometric invariant.

Run: uv run --with sympy python research/vafa-witten-s-duality-2/work/appendix-basis-diagnostic.py
"""

import sympy as sp

s = sp.symbols("s")
R = sp.Rational
N = 4

B2 = [
    1,
    1 / (8 * s**3),
    R(3, 2) - R(3, 2) / s**2 + R(3, 8) / s**4 + R(1, 128) / s**6,
]
B3 = [1, R(3, 4) / s**3, 3 - R(9, 4) / s**4 + R(3, 4) / s**6]
B4 = [
    1,
    -1 + R(3, 2) / s**2 + R(1, 4) / s**3,
    R(3, 2) + 6 / s + R(3, 4) / s**2 - R(25, 4) / s**3
    - R(3, 4) / s**4 + R(5, 4) / s**5 + R(39, 128) / s**6,
    R(31, 2) - R(159, 4) / s**2 - R(19, 8) / s**3
    + R(285, 8) / s**4 + R(61, 16) / s**5 - R(1639, 128) / s**6
    - R(21, 8) / s**7 + R(389, 256) / s**8 + R(215, 512) / s**9,
    56 * s - R(85, 8) - 165 / s + R(39, 8) / s**2
    + R(2141, 8) / s**3 + 6 / s**4 - R(3819, 16) / s**5
    - R(5991, 256) / s**6 + R(7083, 64) / s**7
    + R(10127, 512) / s**8 - R(12691, 512) / s**9
    - R(779, 128) / s**10 + R(133, 64) / s**11
    + R(20047, 32768) / s**12,
]
B5 = [
    1,
    -2 + 1 / s**2,
    -6 * s + 4 - R(1, 2) / s**2 - R(9, 2) / s**3
    - R(1, 4) / s**4 + R(5, 8) / s**5 + R(5, 64) / s**6 + 6 / s,
    20 + 24 * s - 16 * s**2 - R(237, 32) / s**6
    + R(9, 64) / s**9 + 3 / s**3 - R(9, 8) / s**7
    + 26 / s**4 - 12 / s - R(67, 2) / s**2
    + R(7, 4) / s**5 + R(45, 64) / s**8,
    -100 + 86 * s + 134 * s**2 - 56 * s**3
    - R(357, 32) / s**6 - R(831, 64) / s**9
    + R(1871, 8192) / s**12 + 219 / s**3
    - R(701, 256) / s**10 + R(1101, 16) / s**7
    - R(173, 8) / s**4 - 141 / s + 72 / s**2
    - R(5545, 32) / s**5 + R(1369, 128) / s**8
    + R(237, 256) / s**11,
]
B7 = [
    1,
    24 * s - 6 / s,
    360 * s**2 - 180 + 30 / s**2 - R(9, 4) / s**4 + R(3, 32) / s**6,
    4160 * s**3 - 3200 * s + 1020 / s - 210 / s**3
    + R(135, 4) / s**5 - R(55, 16) / s**7 + R(5, 32) / s**9,
    40560 * s**4 - 43380 * s**2 + 20280 - 6480 / s**2
    + R(7065, 4) / s**4 - R(6255, 16) / s**6
    + R(975, 16) / s**8 - R(735, 128) / s**10
    + R(495, 2048) / s**12,
]


def multiply(left, right, degree):
    return [
        sp.expand(sum(left[i] * right[k - i]
                      for i in range(k + 1)
                      if i < len(left) and k - i < len(right)))
        for k in range(degree + 1)
    ]


def inverse(series, degree):
    result = [sp.Integer(1)]
    for k in range(1, degree + 1):
        result.append(sp.expand(-sum(series[i] * result[k - i]
                                     for i in range(1, k + 1)
                                     if i < len(series))))
    return result


def power(series, exponent, degree):
    if exponent < 0:
        return power(inverse(series, degree), -exponent, degree)
    result = [sp.Integer(1)] + [sp.Integer(0)] * degree
    for _ in range(exponent):
        result = multiply(result, series, degree)
    return result


def boundary_coefficient(a2, a5, a7):
    x = multiply(power(a5, 2, 4), power(a7, 3, 4), 4)
    y = multiply(x, power(a2, 2, 2), 2)
    u = 2 * s / (1 + 2 * s)
    v = -2 * s / (1 - 2 * s)
    term_zero = sp.factor(-u**2 * v**4 * x[4] / (2 * s))
    term_fiber = sp.factor(2 * s * u**-2 * y[2])
    return (
        sp.residue(term_zero / s, s, 0),
        sp.residue(term_fiber / s, s, 0),
    )


if __name__ == "__main__":
    a2 = multiply(B3, power(B2, 2, 2), 2)
    a5 = multiply(B5, inverse(B4, 4), 4)
    converted = boundary_coefficient(a2, a5, B7)
    literal = boundary_coefficient(B2, B5, B7)
    print("Converted basis, signed SW terms:", converted)
    print("Converted basis, total:", sum(converted))
    print("Literal Appendix labels, total:", sum(literal))
