import random
from itertools import product

from mzn import needs_minizinc, solve

pytestmark = needs_minizinc


def brute_force(value):
    return max(
        sum(v * t for v, t in zip(value, taken))
        for taken in product([0, 1], repeat=len(value))
        if all(a + b <= 1 for a, b in zip(taken, taken[1:]))
    )


def test_matches_brute_force():
    rng = random.Random(10)
    for n in [1, 2, 3, 5, 8, 10]:
        value = [rng.randint(1, 20) for _ in range(n)]
        taken = solve("house_robber.mzn", {"n": n, "value": value})["taken"]
        assert all(a + b <= 1 for a, b in zip(taken, taken[1:]))
        assert sum(v * t for v, t in zip(value, taken)) == brute_force(value)
