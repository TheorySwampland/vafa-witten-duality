"""Explore the first rank-three collision of Nekrasov pole hyperplanes.

Run with: uv run --with sympy python research/vafa-witten-s-duality-2/work/residue-collision.py
The calculation uses exact arithmetic over Q(i), not floating point.
"""

from functools import lru_cache

import sympy as sp


@lru_cache(None)
def partition(size, largest=None):
    if size == 0:
        return ((),)
    if largest is None:
        largest = size
    return tuple(
        (first,) + rest
        for first in range(min(size, largest), 0, -1)
        for rest in partition(size - first, first)
    )


def colored_partition(size, rank):
    if rank == 1:
        yield from ((part,) for part in partition(size))
        return
    for first_size in range(size + 1):
        for first in partition(first_size):
            for rest in colored_partition(size - first_size, rank - 1):
                yield (first,) + rest


s = sp.Symbol("s")


def localization_term(diagram):
    result = sp.Integer(1)
    for color, current in enumerate(diagram):
        for row, length in enumerate(current, 1):
            for column in range(1, length + 1):
                arm = length - column
                for other_color, other in enumerate(diagram):
                    leg = sum(length >= column for length in other) - row
                    first = color - other_color - s * leg + sp.I * s * (arm + 1)
                    second = color - other_color - s * (leg + 1) + sp.I * s * arm
                    if first - 1 == 0 or second + 1 == 0:
                        return sp.Integer(0)
                    result *= (first - 1) * (second + 1) / (first * second)
    return sp.cancel(result)


def order_at(polynomial, point):
    order = 0
    while sp.simplify(polynomial.subs(s, point)) == 0:
        polynomial = sp.diff(polynomial, s)
        order += 1
    return order


point = -1 / (1 + sp.I)
for degree in range(1, 5):
    term = [localization_term(diagram) for diagram in colored_partition(degree, 3)]
    coefficient = sp.factor(sum(term))
    numerator, denominator = sp.fraction(coefficient)
    pole_order = order_at(denominator, point) - order_at(numerator, point)
    print(f"degree={degree}, terms={len(term)}, nonzero={sum(value != 0 for value in term)}, pole_order={max(0, pole_order)}", flush=True)
    if pole_order > 0:
        leading = sp.simplify(sp.cancel((s - point) ** pole_order * coefficient).subs(s, point))
        print(f"leading Laurent coefficient: {leading}", flush=True)
