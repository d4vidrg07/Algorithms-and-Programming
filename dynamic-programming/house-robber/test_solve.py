import random
from itertools import combinations

import pytest

from solve import solve_memoization, solve_tabulation

SOLVERS = [solve_tabulation, solve_memoization]


def brute_force(items):
    best = 0
    for size in range(1, len(items) + 1):
        for houses in combinations(range(len(items)), size):
            if all(b - a >= 2 for a, b in zip(houses, houses[1:])):
                best = max(best, sum(items[h] for h in houses))
    return best


@pytest.mark.parametrize("solver", SOLVERS)
@pytest.mark.parametrize("items, expected", [
    ([4], (4, [1])),
    ([3, 1], (3, [1])),
    ([6, 7, 6], (12, [1, 3])),
    ([2, 9, 2, 1, 4], (13, [2, 5])),
])
def test_small_streets(solver, items, expected):
    assert solver(items) == expected


@pytest.mark.parametrize("solver", SOLVERS)
def test_matches_brute_force(solver):
    rng = random.Random(3)
    for _ in range(150):
        items = [rng.randint(1, 20) for _ in range(rng.randint(1, 10))]
        total, taken = solver(items)
        assert total == brute_force(items)
        assert total == sum(items[h - 1] for h in taken)
        assert all(b - a >= 2 for a, b in zip(taken, taken[1:]))
