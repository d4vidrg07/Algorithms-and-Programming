import random
from itertools import permutations

from mzn import needs_minizinc, solve

pytestmark = needs_minizinc

GROUPS = ["Blue", "Orange", "Green", "Red"]
COMPATIBILITY = [
    [100, 60, 25, 0],
    [60, 100, 0, 45],
    [25, 0, 100, 70],
    [0, 45, 70, 100],
]


def percent(donor, recipient):
    return COMPATIBILITY[GROUPS.index(donor)][GROUPS.index(recipient)]


def brute_force(donors, recipients):
    """Best total over every valid assignment, or None if there is none."""
    totals = []
    for order in permutations(recipients):
        values = [percent(d, r) for d, r in zip(donors, order)]
        if all(values):
            totals.append(sum(values))
    return max(totals, default=None)


def run(donors, recipients):
    return solve("kidney_exchange.mzn", {
        "n": len(donors),
        "donor_groups": f"[{', '.join(donors)}]",
        "recipient_groups": f"[{', '.join(recipients)}]",
    })


def test_incompatible_pair_has_no_solution():
    assert run(["Blue"], ["Red"]) is None


def test_matches_brute_force():
    rng = random.Random(12)
    for n in [1, 2, 3, 4, 5, 6, 6, 6]:
        donors = rng.choices(GROUPS, k=n)
        recipients = rng.choices(GROUPS, k=n)
        solution = run(donors, recipients)
        expected = brute_force(donors, recipients)
        if expected is None:
            assert solution is None
            continue
        match = solution["match"]
        assert sorted(match) == list(range(1, n + 1))
        values = [percent(donors[i], recipients[r - 1]) for i, r in enumerate(match)]
        assert all(values) and sum(values) == expected
