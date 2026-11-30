"""Reproduce finite-dimensional checks for the Bargmann memory results."""

from itertools import permutations

import numpy as np
from numpy.testing import assert_allclose


CYCLIC = (1, 2, 0)
SLOTS = tuple(permutations(range(3)))
PAULI = (
    np.array([[0, 1], [1, 0]]),
    np.array([[0, -1j], [1j, 0]]),
    np.diag([1, -1]),
)


def tensor3(a, b, c):
    return np.kron(np.kron(a, b), c)


def permutation(dimension, order):
    labels = np.array(list(np.ndindex((dimension,) * 3)))
    targets = np.ravel_multi_index(labels[:, order].T, (dimension,) * 3)
    matrix = np.zeros((dimension**3, dimension**3))
    matrix[targets, np.arange(dimension**3)] = 1
    return matrix


def signed_cycle(dimension):
    cycle = permutation(dimension, CYCLIC)
    return (cycle - cycle.T) / (2j)


def inner(a, b):
    return np.vdot(a, b)


def trace_product(a, b):
    return np.einsum("ij,ji->", a, b)


def exact_twirl(operator, dimension):
    # Schur–Weyl twirling is orthogonal projection onto the permutation span.
    # The least-squares solve also handles the dependent span in dimension two.
    basis = [permutation(dimension, order) for order in SLOTS]
    gram = [[inner(left, right) for right in basis] for left in basis]
    overlaps = [inner(element, operator) for element in basis]
    coefficients = np.linalg.lstsq(gram, overlaps, rcond=None)[0]
    return sum(coefficient * element for coefficient, element in zip(coefficients, basis))


def projector(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj()) / inner(vector, vector)


def source_triple(dimension):
    kets = np.zeros((3, dimension), dtype=complex)
    kets[:, :2] = [[1, 0], [1, 1], [1, 1j]]
    background = np.eye(dimension) / dimension
    return tuple((projector(ket) + background) / 2 for ket in kets)


def check_endpoints():
    # No carryover: measure a uniformly selected, oriented XYZ assignment.
    signed_paulis = [
        (-1) ** sum(a > b for i, a in enumerate(order) for b in order[i + 1 :])
        * tensor3(*(PAULI[axis] for axis in order))
        for order in SLOTS
    ]
    assert_allclose(sum(signed_paulis) / 4, signed_cycle(2), atol=1e-12)
    pure = [projector(ket) for ket in ([1, 0], [1, 1], [1, 1j])]
    assert_allclose(trace_product(signed_cycle(2), tensor3(*pure)), 1 / 4)
    assert_allclose(trace_product(signed_cycle(2), tensor3(*pure).conj()), -1 / 4)

    # The two controlled swaps with slot zero as the buffer apply the inverse
    # cycle on the control-one path. Reading -Y gives the forward signed score.
    for dimension in (2, 4):
        swap_first_second = permutation(dimension, (1, 0, 2))
        swap_first_third = permutation(dimension, (2, 1, 0))
        control_one = swap_first_third @ swap_first_second
        assert_allclose(control_one, permutation(dimension, CYCLIC).T)
        assert_allclose(-(control_one - control_one.T) / (2j), signed_cycle(dimension))
    print("Endpoint circuits: signed Pauli score and controlled-swap orientation verified.")


def embed_score(dimension, sector, score):
    embedded = np.zeros((dimension**3, dimension**3), dtype=score.dtype)
    local = np.array(list(np.ndindex((sector,) * 3)))
    for offset in range(0, dimension, sector):
        indexes = np.ravel_multi_index((local + offset).T, (dimension,) * 3)
        embedded[np.ix_(indexes, indexes)] = score
    return embedded


def pinched_score(dimension, fixed_slot):
    labels = np.array(list(np.ndindex((dimension,) * 3)))
    recorded = labels[:, fixed_slot]
    score = signed_cycle(dimension) * (recorded[:, None] == recorded[None, :])
    return score


def check_pinching(score, dimension, fixed_slot):
    expected_support = []
    for labels in np.ndindex((dimension,) * 3):
        fixed = labels[fixed_slot]
        others = [value for index, value in enumerate(labels) if index != fixed_slot]
        expected_support.append(others.count(fixed) == 1)
    assert_allclose(np.any(score != 0, axis=0), expected_support)
    assert np.count_nonzero(expected_support) == 2 * dimension * (dimension - 1)
    assert_allclose(inner(score, score).real, dimension * (dimension - 1) / 2)
    assert_allclose(np.linalg.eigvalsh(score)[[0, -1]], [-0.5, 0.5])


def check_conditional_pair_score(score, dimension, fixed_slot):
    # When the recorded label is a, the other two registers interfere only
    # between |a,c> and |c,a>, for c different from a. Their Y score is -Y/2.
    conditional = np.zeros_like(score)
    first_free, second_free = [slot for slot in range(3) if slot != fixed_slot]
    for anchor in range(dimension):
        for partner in range(dimension):
            if partner == anchor:
                continue
            outgoing = [anchor] * 3
            incoming = [anchor] * 3
            incoming[second_free] = partner
            outgoing[first_free] = partner
            indices = np.ravel_multi_index(np.array([incoming, outgoing]).T, (dimension,) * 3)
            conditional[np.ix_(indices, indices)] = -PAULI[1] / 2
    assert_allclose(conditional, score)


def combine_subsystems(first, second, p, q):
    # Interleave the p,q factors of each arriving register in rows and columns.
    factor_order = ((p,) * 3 + (q,) * 3) * 2
    slot_order = (0, 3, 1, 4, 2, 5, 6, 9, 7, 10, 8, 11)
    product = np.kron(first, second)
    return product.reshape(factor_order).transpose(slot_order).reshape(((p * q) ** 3,) * 2)


def check_projection_scores():
    for dimension in (2, 4, 8):
        ambient_score = signed_cycle(dimension)
        norm_squared = dimension * (dimension**2 - 1) / 2
        assert_allclose(inner(ambient_score, ambient_score).real, norm_squared)
        for sector in (2, 4, 8):
            if sector > dimension:
                continue
            symmetric = embed_score(dimension, sector, signed_cycle(sector))
            symmetric_gamma = (sector**2 - 1) / (dimension**2 - 1)
            assert_allclose(inner(ambient_score, symmetric) / norm_squared, symmetric_gamma)
            if dimension <= 4:
                assert_allclose(exact_twirl(symmetric, dimension), symmetric_gamma * ambient_score, atol=1e-12)
            for p in (1, 2, 4):
                if p >= sector:
                    continue
                q = sector // p
                p_cycle = permutation(p, CYCLIC)
                real_cycle = (p_cycle + p_cycle.T) / 2
                asymmetric_gamma = (p**2 + 1) * (q - 1) / (2 * (dimension**2 - 1))
                for fixed_slot in (0, 2):
                    pinched = pinched_score(q, fixed_slot)
                    check_pinching(pinched, q, fixed_slot)
                    check_conditional_pair_score(pinched, q, fixed_slot)
                    compressed = combine_subsystems(real_cycle, pinched, p, q)
                    score = embed_score(dimension, sector, compressed)
                    assert_allclose(inner(ambient_score, score) / norm_squared, asymmetric_gamma)
                    pass_rank = 2 * dimension * p**2 * (q - 1)
                    assert np.count_nonzero(np.any(score != 0, axis=0)) == pass_rank
                    if dimension <= 4:
                        assert_allclose(exact_twirl(score, dimension), asymmetric_gamma * ambient_score, atol=1e-12)
        print(f"d={dimension}: symmetric and asymmetric attenuation and pass ranks verified.")


def check_twirled_sources(dimension):
    states = source_triple(dimension)
    original = tensor3(*states)
    forward = exact_twirl(original, dimension)
    conjugate = exact_twirl(original.conj(), dimension)
    score = signed_cycle(dimension)
    chirality = np.trace(states[0] @ states[1] @ states[2]).imag
    assert_allclose(trace_product(score, forward), chirality)
    assert_allclose(trace_product(score, conjugate), -chirality)
    delta_coefficient = 2 * chirality / inner(score, score).real
    assert_allclose(forward - conjugate, delta_coefficient * score, atol=1e-14)
    assert np.linalg.eigvalsh(conjugate).min() >= 1 / (8 * dimension**3) - 1e-14
    return forward, conjugate, delta_coefficient


def random_complex(shape, rng):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def instrument(input_width, output_width, rng):
    num_branches = (input_width + output_width - 1) // output_width + 1
    isometry = np.linalg.qr(random_complex((num_branches * output_width, input_width), rng))[0]
    return np.split(isometry, num_branches)


def weighted_cycle_trace(composite, cycle, dimension):
    gram = composite @ composite.conj().T
    lifted = np.kron(composite, np.eye(dimension))
    transformed_cycle = lifted @ cycle @ lifted.conj().T
    weighted_cycle = np.kron(np.linalg.pinv(gram, hermitian=True), np.eye(dimension))
    whitened_norm = inner(transformed_cycle, weighted_cycle @ transformed_cycle).real

    effect = composite.conj().T @ composite
    row_projection = composite.conj().T @ np.linalg.pinv(gram, hermitian=True) @ composite
    second_marginal = np.trace(effect.reshape((dimension,) * 4), axis1=0, axis2=2)
    first_marginal = np.trace(row_projection.reshape((dimension,) * 4), axis1=1, axis2=3)
    assert_allclose(whitened_norm, trace_product(second_marginal, first_marginal).real, atol=1e-11)
    return lifted, transformed_cycle, whitened_norm


def check_adaptive_bounds(dimension, first_width, second_width, sources, rng):
    forward, conjugate, coefficient = sources
    cycle = permutation(dimension, CYCLIC)
    matrix_sum = 0.0
    chi_square = 0.0
    observed_forward = 0.0
    observed_conjugate = 0.0
    for first in instrument(dimension, first_width, rng):
        prelude = np.kron(first, np.eye(dimension))
        first_projection = np.linalg.pinv(first) @ first
        first_bound = 0.0
        for second in instrument(first_width * dimension, second_width, rng):
            composite = second @ prelude
            lifted, transformed_cycle, matrix_score = weighted_cycle_trace(composite, cycle, dimension)
            effect = composite.conj().T @ composite
            branch_bound = second_width * trace_product(effect, np.kron(np.eye(dimension), first_projection)).real
            assert matrix_score <= branch_bound + 1e-11
            first_bound += matrix_score

            image_plus = lifted @ forward @ lifted.conj().T
            image_minus = lifted @ conjugate @ lifted.conj().T
            for row in instrument(second_width * dimension, 1, rng):
                measurement = row.conj().T @ row
                plus = trace_product(measurement, image_plus).real
                minus = trace_product(measurement, image_minus).real
                contrast = coefficient * trace_product(measurement, transformed_cycle).imag
                assert_allclose(plus - minus, contrast, atol=1e-14)
                observed_forward += plus
                observed_conjugate += minus
                chi_square += contrast**2 / minus
        assert first_bound <= first_width * second_width * inner(first, first).real + 1e-11
        matrix_sum += first_bound
    assert matrix_sum <= dimension * first_width * second_width + 1e-11
    assert_allclose([observed_forward, observed_conjugate], [1, 1], atol=1e-12)
    assert chi_square <= coefficient**2 * 8 * dimension**3 * matrix_sum + 1e-11


def check_rank_deficient_branch(rng):
    dimension = 3
    # All rows are proportional, so the inverse on the branch support matters.
    composite = random_complex((2, 1), rng) @ random_complex((1, dimension**2), rng)
    weighted_cycle_trace(composite, permutation(dimension, CYCLIC), dimension)


def main():
    check_endpoints()
    check_projection_scores()
    rng = np.random.default_rng(20261130)
    check_rank_deficient_branch(rng)
    for dimension in (2, 3, 4):
        sources = check_twirled_sources(dimension)
        for first_width in range(1, dimension + 1):
            for second_width in range(1, dimension + 1):
                check_adaptive_bounds(dimension, first_width, second_width, sources, rng)
        print(f"d={dimension}: twirled source contrast and adaptive Kraus bounds verified.")


if __name__ == "__main__":
    main()
