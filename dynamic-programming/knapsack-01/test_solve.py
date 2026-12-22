import random
from itertools import combinations

import pytest

from solve import Item, solve_memoization, solve_tabulation

SOLVERS = [solve_tabulation, solve_memoization]


def make_items(pairs):
    return [Item(i, value, weight) for i, (value, weight) in enumerate(pairs, start=1)]


def brute_force(items, capacity):
    return max(
        sum(item.value for item in group)
        for size in range(len(items) + 1)
        for group in combinations(items, size)
        if sum(item.weight for item in group) <= capacity
    )


@pytest.mark.parametrize("solver", SOLVERS)
@pytest.mark.parametrize("pairs, capacity, expected", [
    ([(10, 4), (12, 6), (9, 3)], 8, (19, [1, 3])),
    ([(10, 4), (12, 6)], 0, (0, [])),
    ([(10, 4), (12, 6)], 3, (0, [])),
    ([(10, 4), (12, 6)], 10, (22, [1, 2])),
    ([], 5, (0, [])),
])
def test_small_cases(solver, pairs, capacity, expected):
    assert solver(make_items(pairs), capacity) == expected


@pytest.mark.parametrize("solver", SOLVERS)
def test_matches_brute_force(solver):
    rng = random.Random(5)
    for _ in range(120):
        items = make_items([(rng.randint(1, 30), rng.randint(1, 10)) for _ in range(rng.randint(0, 8))])
        capacity = rng.randint(0, 25)
        value, taken = solver(items, capacity)
        assert value == brute_force(items, capacity)
        chosen = [items[i - 1] for i in taken]
        assert sum(item.value for item in chosen) == value
        assert sum(item.weight for item in chosen) <= capacity


def test_both_versions_choose_the_same_items():
    rng = random.Random(6)
    for _ in range(120):
        items = make_items([(rng.randint(1, 9), rng.randint(1, 6)) for _ in range(rng.randint(0, 10))])
        capacity = rng.randint(0, 25)
        assert solve_tabulation(items, capacity) == solve_memoization(items, capacity)
