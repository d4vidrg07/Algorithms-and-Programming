import random

import pytest

import solve
import solve_descending


def run(module, values):
    result = list(values)
    module.quicksort(result, 0, len(result) - 1)
    return result


@pytest.mark.parametrize("values", [
    [], [1], [2, 1], [1, 2, 3, 4], [4, 3, 2, 1], [5, 5, 5, 5], [3, 1, 3, 3, 2],
])
def test_small_lists(values):
    assert run(solve, values) == sorted(values)
    assert run(solve_descending, values) == sorted(values, reverse=True)


def test_random_lists_with_repeated_values():
    rng = random.Random(1)
    for _ in range(300):
        values = [rng.randint(-10, 10) for _ in range(rng.randint(0, 30))]
        assert run(solve, values) == sorted(values)
        assert run(solve_descending, values) == sorted(values, reverse=True)


def test_partition_puts_the_pivot_in_its_place():
    values = [7, 2, 9, 4, 5]
    p = solve.partition(values, 0, 4)
    assert values[p] == 5
    assert all(x <= 5 for x in values[:p]) and all(x >= 5 for x in values[p + 1:])


def test_only_the_given_range_is_sorted():
    values = [9, 3, 2, 1, 0]
    solve.quicksort(values, 1, 3)
    assert values == [9, 1, 2, 3, 0]
