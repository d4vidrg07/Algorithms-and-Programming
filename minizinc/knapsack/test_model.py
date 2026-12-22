import random
from itertools import product

import pytest

from mzn import needs_minizinc, solve

pytestmark = needs_minizinc


def brute_force(value, weight, capacity, copies):
    return max(
        sum(v * t for v, t in zip(value, taken))
        for taken in product(range(copies + 1), repeat=len(value))
        if sum(w * t for w, t in zip(weight, taken)) <= capacity
    )


@pytest.mark.parametrize("model, copies", [("knapsack_01.mzn", 1), ("knapsack_two_copies.mzn", 2)])
def test_matches_brute_force(model, copies):
    rng = random.Random(11)
    for n in [1, 3, 5, 6]:
        value = [rng.randint(1, 30) for _ in range(n)]
        weight = [rng.randint(1, 10) for _ in range(n)]
        capacity = rng.randint(0, 25)
        data = {"n": n, "capacity": capacity, "value": value, "weight": weight}
        taken = solve(model, data)["taken"]
        assert max(taken) <= copies
        assert sum(w * t for w, t in zip(weight, taken)) <= capacity
        assert sum(v * t for v, t in zip(value, taken)) == brute_force(value, weight, capacity, copies)
