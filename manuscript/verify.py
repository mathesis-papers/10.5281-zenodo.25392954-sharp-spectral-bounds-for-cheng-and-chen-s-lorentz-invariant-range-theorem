from fractions import Fraction
import json


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def matrix_product(left, right):
    return [[dot(row, column) for column in zip(*right)] for row in left]


def trace_product(left, right):
    return sum(dot(row, column) for row, column in zip(left, zip(*right)))


def spin_flip(vector):
    dimension = len(vector)
    return [(-1) ** index.bit_count() * vector[dimension - 1 - index]
            for index in range(dimension)]


def overlaps(basis, spectrum):
    flipped = [spin_flip(vector) for vector in basis]
    weighted_rows = [[weight * component for component in vector]
                     for weight, vector in zip(spectrum, basis)]
    weighted_flipped = [[weight * component for component in vector]
                        for weight, vector in zip(spectrum, flipped)]
    rho = matrix_product(list(zip(*basis)), weighted_rows)
    partner = matrix_product(list(zip(*flipped)), weighted_flipped)
    overlap = trace_product(rho, partner)
    spectral = sum(spectrum[row] * spectrum[column] * dot(vector, other) ** 2
                   for row, vector in enumerate(basis)
                   for column, other in enumerate(flipped))
    assert overlap == spectral
    return overlap


def paired_basis(dimension, pairing):
    order = [None] * dimension
    for coordinate, (first, second) in enumerate(pairing):
        order[first], order[second] = coordinate, dimension - 1 - coordinate
    return [[int(index == coordinate) for index in range(dimension)]
            for coordinate in order]


def rotate(basis, first, second):
    left, right = basis[first], basis[second]
    basis[first] = [(3 * a + 4 * b) * Fraction(1, 5) for a, b in zip(left, right)]
    basis[second] = [(-4 * a + 3 * b) * Fraction(1, 5) for a, b in zip(left, right)]


def main():
    counts = {'spectral_endpoint_states': 0, 'other_spectral_states': 0,
              'lower_purity_endpoint_states': 0}
    dimensions = [2, 8, 32]
    for dimension in dimensions:
        adjacent = [(index, index + 1) for index in range(0, dimension, 2)]
        opposite = [(index, dimension - 1 - index) for index in range(dimension // 2)]
        for rank in sorted({1, 2, dimension // 2, dimension}):
            for exponent in (0, 1, 2):
                weights = [index ** exponent for index in range(rank, 0, -1)]
                spectrum = [Fraction(weight, sum(weights)) for weight in weights]
                spectrum.extend([0] * (dimension - rank))
                lower = 2 * sum(spectrum[a] * spectrum[b] for a, b in opposite)
                upper = 2 * sum(spectrum[a] * spectrum[b] for a, b in adjacent)
                assert overlaps(paired_basis(dimension, opposite), spectrum) == lower
                assert overlaps(paired_basis(dimension, adjacent), spectrum) == upper
                counts['spectral_endpoint_states'] += 2
                rotated = paired_basis(dimension, adjacent)
                for index in range(min(6, dimension - 1)):
                    rotate(rotated, index, index + 1)
                    assert lower <= overlaps(rotated, spectrum) <= upper
                    counts['other_spectral_states'] += 1

        basis = paired_basis(dimension, opposite)
        for step in range(6):
            probability = Fraction(5 + step, 10)
            spectrum = ([2 * probability / dimension] * (dimension // 2) +
                        [2 * (1 - probability) / dimension] * (dimension // 2))
            purity = dot(spectrum, spectrum)
            assert overlaps(basis, spectrum) == max(0, Fraction(2, dimension) - purity)
            counts['lower_purity_endpoint_states'] += 1
            weight = Fraction(step, 5)
            spectrum = [2 * (1 - weight) / dimension] * (dimension // 2) + [0] * (dimension // 2)
            spectrum[0] += weight
            purity = dot(spectrum, spectrum)
            assert overlaps(basis, spectrum) == max(0, Fraction(2, dimension) - purity)
            counts['lower_purity_endpoint_states'] += 1
    print(json.dumps({'dimensions': dimensions, 'arithmetic': 'exact rational', **counts}, indent=2))


if __name__ == '__main__':
    main()
