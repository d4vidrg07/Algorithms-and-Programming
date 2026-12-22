import random
from itertools import combinations

import pytest

from solve import rob


def brute_force(items):
    best = 0
    for size in range(1, len(items) + 1):
        for houses in combinations(range(len(items)), size):
            if all(b - a >= 3 for a, b in zip(houses, houses[1:])):
                best = max(best, sum(items[h] for h in houses))
    return best


@pytest.mark.parametrize("items, expected", [
    ([4], 4),
    ([5, 1, 5], 5),             # only two houses apart: not allowed
    ([5, 1, 1, 5], 10),
    ([2, 9, 2, 1, 4, 6], 15),
])
def test_small_streets(items, expected):
    assert rob(items) == expected


def test_matches_brute_force():
    rng = random.Random(4)
    for _ in range(200):
        items = [rng.randint(0, 20) for _ in range(rng.randint(1, 11))]
        assert rob(items) == brute_force(items)
