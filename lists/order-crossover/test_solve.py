import random

import pytest

from solve import order_crossover


def reference(parent1, parent2, low, high):
    """Same operator built in a different way: rotate parent2 and fill the gaps."""
    n = len(parent1)
    segment = parent1[low:high]
    rest = [gene for gene in parent2[high:] + parent2[:high] if gene not in segment]
    child = [None] * n
    child[low:high] = segment
    for offset, gene in enumerate(rest):
        child[(high + offset) % n] = gene
    return child


def test_example():
    parent1 = [8, 11, 3, 5, 6, 4, 2, 12, 1, 9, 7, 10]
    parent2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    assert order_crossover(parent1, parent2, 6, 9) == [4, 5, 6, 7, 8, 9, 2, 12, 1, 10, 11, 3]


@pytest.mark.parametrize("low, high, expected", [
    (0, 4, [1, 2, 3, 4]),       # the whole first parent
    (2, 2, [4, 3, 2, 1]),       # empty segment: the second parent
    (0, 1, [1, 3, 2, 4]),
    (3, 4, [3, 2, 1, 4]),       # the segment ends at the last position
])
def test_limits(low, high, expected):
    assert order_crossover([1, 2, 3, 4], [4, 3, 2, 1], low, high) == expected


def test_does_not_change_the_parents():
    parent1, parent2 = [1, 2, 3], [3, 2, 1]
    order_crossover(parent1, parent2, 1, 2)
    assert (parent1, parent2) == ([1, 2, 3], [3, 2, 1])


def test_matches_the_reference_on_random_parents():
    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(1, 12)
        parent1, parent2 = rng.sample(range(n), n), rng.sample(range(n), n)
        low, high = sorted((rng.randint(0, n), rng.randint(0, n)))
        assert order_crossover(parent1, parent2, low, high) == reference(parent1, parent2, low, high)
