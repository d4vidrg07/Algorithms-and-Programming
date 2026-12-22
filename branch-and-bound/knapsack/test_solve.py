import random
from itertools import combinations

import pytest

from solve import solve


def brute_force(items, capacity):
    return max(
        sum(value for value, _ in group)
        for size in range(len(items) + 1)
        for group in combinations(items, size)
        if sum(weight for _, weight in group) <= capacity
    )


@pytest.mark.parametrize("items, capacity, expected", [
    ([(10, 4), (12, 6), (9, 3)], 8, (19, [1, 3])),
    ([(60, 10), (100, 20), (120, 30)], 50, (220, [2, 3])),
    ([(5, 1), (6, 2)], 10, (11, [1, 2])),
    ([(5, 1)], 0, (0, [])),
    ([], 10, (0, [])),
])
def test_small_cases(items, capacity, expected):
    assert solve(items, capacity) == expected


def test_matches_brute_force():
    rng = random.Random(8)
    for _ in range(200):
        items = [(rng.randint(1, 30), rng.randint(1, 10)) for _ in range(rng.randint(0, 9))]
        capacity = rng.randint(0, 30)
        value, taken = solve(items, capacity)
        assert value == brute_force(items, capacity)
        assert sum(items[i - 1][0] for i in taken) == value
        assert sum(items[i - 1][1] for i in taken) <= capacity
