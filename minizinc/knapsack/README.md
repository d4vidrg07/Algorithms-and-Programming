# Knapsack as constraints

Two models of the knapsack problem: each item can be taken once (`knapsack_01.mzn`) or up to twice (`knapsack_two_copies.mzn`).

## Approach

- One integer variable per item with the number of copies taken.
- Constraint: the total weight does not exceed the capacity.
- Objective: maximise the total value.

The only difference between both models is the domain of the variables, `0..1` or `0..2`. In the [dynamic programming version](../../dynamic-programming/knapsack-01) the same change would need another option in the recurrence.

## Example

`example.dzn` has the items (value, weight) `(10, 4) (12, 6) (9, 3)` and capacity 8:

| Model | Taken | Total value |
|---|---|---|
| `knapsack_01.mzn` | `[1, 0, 1]` | 19 |
| `knapsack_two_copies.mzn` | `[2, 0, 0]` | 20 |

## Run

    minizinc --solver gecode knapsack_01.mzn example.dzn
    pytest

Needs [MiniZinc](https://www.minizinc.org/) with the Gecode solver. Tested with MiniZinc 2.8.2.
The tests compare the results with a brute force solution.
