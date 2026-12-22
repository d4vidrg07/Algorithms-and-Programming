from typing import List, Tuple


def build_pascal_table_k(n: int, k: int) -> List[List[int]]:
    """Pascal's triangle up to row n, keeping only the columns 0..min(i, k).

    table[i][j] = C(i, j). For example, build_pascal_table_k(4, 2) returns
    [[1], [1, 1], [1, 2, 1], [1, 3, 3], [1, 4, 6]].
    """
    table: List[List[int]] = []

    for i in range(0, n+1):
        row = []
        for j in range(min(i, k) + 1):
            # the first column and the diagonal are 1
            if j == 0 or j == i:
                row.append(1)
            # the rest: the cell above on the left + the cell above
            else:
                row.append(table[i-1][j-1] + table[i-1][j])
        table.append(row)
    return table


def solve_project_teams(n: int, k: int) -> Tuple[int, List[List[int]]]:
    """Number of teams of k people out of n, and the table used to count them."""
    if k < 0 or k > n:
        return 0, [[]]
    table = build_pascal_table_k(n, k)
    teams = table[n][k]
    return teams, table


def solve_teams_with_required_member(n: int, k: int) -> Tuple[int, List[List[int]]]:
    """Number of teams of k people out of n when one given person must be in the team."""
    if k > n or k == 0:
        return 0, [[]]
    # one place is already taken: choose k-1 out of the other n-1 people
    table = build_pascal_table_k(n-1, k-1)
    teams = table[n-1][k-1]
    return teams, table
