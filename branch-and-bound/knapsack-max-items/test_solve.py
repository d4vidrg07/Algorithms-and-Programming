import random
from itertools import combinations

import pytest

from solve import solve

ITEMS = [(10, 4), (12, 6), (9, 3), (7, 1)]


def brute_force(items, capacity, max_items):
    return max(
        sum(value for value, _ in group)
        for size in range(min(max_items, len(items)) + 1)
        for group in combinations(items, size)
        if sum(weight for _, weight in group) <= capacity
    )


@pytest.mark.parametrize("max_items, expected", [
    (0, (0, [])),
    (1, (12, [2])),
    (2, (22, [1, 2])),
    (3, (28, [2, 3, 4])),
    (99, (28, [2, 3, 4])),
])
def test_the_limit_changes_the_solution(max_items, expected):
    assert solve(ITEMS, 10, max_items) == expected


def test_matches_brute_force():
    rng = random.Random(9)
    for _ in range(200):
        items = [(rng.randint(1, 30), rng.randint(1, 10)) for _ in range(rng.randint(0, 9))]
        capacity, max_items = rng.randint(0, 30), rng.randint(0, 5)
        value, taken = solve(items, capacity, max_items)
        assert value == brute_force(items, capacity, max_items)
        assert len(taken) <= max_items
        assert sum(items[i - 1][1] for i in taken) <= capacity
