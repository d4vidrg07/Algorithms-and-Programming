# House robber as constraints

The [house robber](../../dynamic-programming/house-robber) problem written as a model. Instead of saying how to find the solution, the model describes which solutions are valid and the solver finds the best one.

## Approach

- One 0/1 variable per house: 1 if it is robbed.
- Constraint: for each pair of neighbours, `taken[i] + taken[i+1] <= 1`.
- Objective: maximise the sum of `taken[i] * value[i]`.

In the dynamic programming version the recurrence builds only valid solutions. Here the model forbids the invalid ones.

## Example

`example.dzn` has the values `[2, 9, 2, 1, 4, 6]`:

    taken = [0, 1, 0, 1, 0, 1]
    Total value = 16

## Run

    minizinc --solver gecode house_robber.mzn example.dzn
    pytest

Needs [MiniZinc](https://www.minizinc.org/) with the Gecode solver. Tested with MiniZinc 2.8.2.
The tests compare the result with a brute force solution.
