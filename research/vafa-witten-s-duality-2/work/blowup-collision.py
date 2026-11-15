"""Exact rank-three blowup-ratio Laurent coefficients at a colliding pole.

Run with: uv run --with sympy python research/vafa-witten-s-duality-2/work/blowup-collision.py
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


field = sp.QQ_I
zero = field.zero
one = field.one
point = field.from_sympy((-1 + sp.I) / 2)
maximum = 12


def polynomial_product(factor):
    result = [one]
    for constant, slope in factor:
        updated = [zero] * (len(result) + 1)
        for index, coefficient in enumerate(result):
            updated[index] += coefficient * constant
            updated[index + 1] += coefficient * slope
        result = updated
    return result


def localization_jet(diagram, alpha, beta):
    numerator = []
    denominator = []
    for color, current in enumerate(diagram):
        for row, length in enumerate(current, 1):
            for column in range(1, length + 1):
                arm = length - column
                for other_color, other in enumerate(diagram):
                    leg = sum(length >= column for length in other) - row
                    first_slope = -alpha * leg + beta * (arm + 1)
                    second_slope = -alpha * (leg + 1) + beta * arm
                    first_constant = field(color - other_color) + point * first_slope
                    second_constant = field(color - other_color) + point * second_slope
                    first_numerator = (first_constant - one, first_slope)
                    second_numerator = (second_constant + one, second_slope)
                    if first_numerator == (zero, zero) or second_numerator == (zero, zero):
                        return {}
                    numerator.extend((first_numerator, second_numerator))
                    denominator.extend(((first_constant, first_slope), (second_constant, second_slope)))
    num = polynomial_product(numerator)
    den = polynomial_product(denominator)
    num_order = next(index for index, value in enumerate(num) if value)
    den_order = next(index for index, value in enumerate(den) if value)
    num, den = num[num_order:], den[den_order:]
    shift = num_order - den_order
    coefficient = []
    for degree in range(maximum - shift + 1):
        value = num[degree] if degree < len(num) else zero
        for index in range(1, min(degree + 1, len(den))):
            value -= den[index] * coefficient[degree - index]
        coefficient.append(value / den[0])
    return {degree + shift: value for degree, value in enumerate(coefficient) if value}


def add(left, right, sign=1):
    result = left.copy()
    for degree, value in right.items():
        result[degree] = result.get(degree, zero) + sign * value
    return {degree: value for degree, value in result.items() if value}


def multiply(left, right):
    result = {}
    for first_degree, first_value in left.items():
        for second_degree, second_value in right.items():
            degree = first_degree + second_degree
            if degree <= maximum:
                result[degree] = result.get(degree, zero) + first_value * second_value
    return {degree: value for degree, value in result.items() if value}


def display(jet, include_regular=False):
    selected = {
        degree: sp.simplify(field.to_sympy(value))
        for degree, value in sorted(jet.items())
        if degree < 0 or include_regular and degree == 0
    }
    return selected


if __name__ == "__main__":
    chart = []
    for name, alpha, beta in (("original", 1, sp.I), ("first blowup", 1, sp.I - 1), ("second blowup", 1 - sp.I, sp.I)):
        coefficient = [{0: one}]
        for degree in range(1, 5):
            total = {}
            for diagram in colored_partition(degree, 3):
                total = add(total, localization_jet(diagram, field.from_sympy(sp.sympify(alpha)), field.from_sympy(sp.sympify(beta))))
            coefficient.append(total)
            print(name, degree, display(total, include_regular=degree <= 2), flush=True)
        chart.append(coefficient)
    denominator, first, second = chart
    quotient = [{0: one}]
    for degree in range(1, 5):
        value = {}
        for index in range(degree + 1):
            value = add(value, multiply(first[index], second[degree - index]))
        for index in range(1, degree + 1):
            value = add(value, multiply(denominator[index], quotient[degree - index]), -1)
        quotient.append(value)
        print("blowup ratio", degree, display(value, include_regular=degree <= 2), flush=True)
