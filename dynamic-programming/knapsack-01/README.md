# 0/1 knapsack

Choose items with a value and a weight so that the total value is the highest possible and the total weight does not exceed the capacity. Each item is taken whole or left out. The result includes the chosen items.

## Approach

`table[i][w]` is the best value with the first `i` items and capacity `w`. For each item there are two options, and the table keeps the best one:

- skip it: `table[i-1][w]`
- take it, if it fits: `table[i-1][w - weight] + value`

To find the items, walk back from the last cell. When the value differs from the row above, that item was taken and its weight is subtracted.

`solve_memoization` solves the same recurrence with recursion and a dictionary, so it only calculates the states it needs.

## Example

Items (value, weight) `(10, 4) (12, 6) (9, 3)` with capacity 8 give `19`, taking items `[1, 3]`.

## Complexity

O(n · capacity) time and space for n items. It depends on the value of the capacity and not only on the number of items, so it is pseudo-polynomial.

Weights must be positive integers.

## Run

    pip install numpy
    pytest

The tests compare both versions with each other and with a brute force solution.
