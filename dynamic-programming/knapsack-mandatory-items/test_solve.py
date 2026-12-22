import random
from itertools import combinations

from solve import knapsack, knapsack_mandatory


def brute_force(items, capacity):
    best = None
    for size in range(len(items) + 1):
        for group in combinations(range(len(items)), size):
            if any(items[i][2] and i not in group for i in range(len(items))):
                continue
            if sum(items[i][1] for i in group) <= capacity:
                total = sum(items[i][0] for i in group)
                best = total if best is None else max(best, total)
    return best


def test_plain_knapsack():
    assert knapsack([(10, 4), (12, 6), (9, 3)], 8) == 19


def test_a_bad_mandatory_item_takes_the_room_of_a_better_one():
    assert knapsack_mandatory([(1, 9, True), (50, 5, False)], 10) == 1


def test_every_item_is_mandatory():
    assert knapsack_mandatory([(3, 2, True), (4, 3, True)], 5) == 7


def test_without_mandatory_items_it_is_the_plain_knapsack():
    items = [(10, 4), (12, 6), (9, 3)]
    assert knapsack_mandatory([(v, w, False) for v, w in items], 8) == knapsack(items, 8)


def test_matches_brute_force():
    rng = random.Random(7)
    checked = 0
    while checked < 150:
        items = [(rng.randint(1, 20), rng.randint(1, 8), rng.random() < 0.3) for _ in range(rng.randint(1, 8))]
        capacity = rng.randint(1, 25)
        expected = brute_force(items, capacity)
        if expected is None:        # the mandatory items do not fit together
            continue
        assert knapsack_mandatory(items, capacity) == expected
        checked += 1
