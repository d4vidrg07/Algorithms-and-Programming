# Knapsack with mandatory items

A 0/1 knapsack where some items must be packed, even if they are not worth it.

## Approach

The problem is reduced to one that is already solved. The mandatory items go in first: their weight is subtracted from the capacity and their value is added to the result. The optional items then compete for the room that is left in a plain knapsack, solved with a table.

## Example

With capacity 10, the mandatory item `(1, 9)` and the optional item `(50, 5)` give `1`: the mandatory item leaves no room for the good one.

## Complexity

O(n · capacity) time and space.

The mandatory items are expected to fit together. If they do not, the function raises an `IndexError`.

## Run

    pytest

The tests compare the result with a brute force solution.
