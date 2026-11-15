"""Exact Weierstrass checks for the two E(3) comparison surfaces.

Run with: uv run --with sympy python research/vafa-witten-s-duality-2/work/section-model.py
"""

import sympy as sp

t = sp.symbols("t")
models = [
    ("disjoint", t**12 + t + 1, sp.Integer(1), sp.Integer(0), sp.Integer(1)),
    (
        "one_intersection",
        t**12 + t**3 + t**2,
        1 + t**6 - t**10 - t,
        t**-2,
        (1 + t**6) * t**-3,
    ),
]

for name, a4, a6, point_x, point_y in models:
    equation = sp.cancel(point_y**2 - point_x**3 - a4 * point_x - a6)
    discriminant = sp.Poly(4 * a4**3 + 27 * a6**2, t)
    repeated_factor = sp.gcd(discriminant, discriminant.diff()).as_expr()
    infinity_discriminant = discriminant.nth(36)
    assert equation == 0
    assert discriminant.degree() == 36
    assert repeated_factor == 1
    assert infinity_discriminant == 4
    print(
        f"{name}: point equation={equation}; discriminant degree=36; "
        f"gcd(discriminant, derivative)={repeated_factor}; "
        f"discriminant at infinity={infinity_discriminant}"
    )
