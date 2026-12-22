from itertools import combinations
from math import comb

from solve import build_pascal_table_k, solve_project_teams, solve_teams_with_required_member


def test_table_is_cut_at_column_k():
    assert build_pascal_table_k(4, 2) == [[1], [1, 1], [1, 2, 1], [1, 3, 3], [1, 4, 6]]


def test_every_team_size_matches_the_binomial_coefficient():
    for n in range(12):
        for k in range(n + 1):
            assert solve_project_teams(n, k)[0] == comb(n, k)


def test_impossible_teams():
    assert solve_project_teams(2, 5) == (0, [[]])
    assert solve_project_teams(2, -1) == (0, [[]])
    assert solve_teams_with_required_member(3, 5) == (0, [[]])
    assert solve_teams_with_required_member(5, 0) == (0, [[]])


def test_required_member_matches_listing_every_team():
    for n in range(1, 9):
        for k in range(1, n + 1):
            teams = [team for team in combinations(range(n), k) if 0 in team]
            assert solve_teams_with_required_member(n, k)[0] == len(teams)
