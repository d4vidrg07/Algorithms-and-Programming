# 0/1 knapsack with branch and bound

The same problem as the [knapsack with dynamic programming](../../dynamic-programming/knapsack-01), solved by exploring a tree of decisions and cutting the branches that cannot win.

## Approach

Each node of the tree decides one item: take it or skip it. A stack holds the nodes to visit, so the search goes in depth. Every node carries an optimistic estimate: its value plus the value of all the undecided items, as if they all fitted.

A branch is cut when:

- its estimate is not better than the best solution found so far, or
- its items weigh more than the capacity.

Skipping an item lowers the estimate by its value and taking it leaves the estimate unchanged, so the bound is updated in O(1) in each step.

## Example

Items (value, weight) `(10, 4) (12, 6) (9, 3)` with capacity 8 give `(19, [1, 3])`.

## Complexity

O(2ⁿ) nodes in the worst case. The pruning makes it much smaller in many cases, but it does not improve the worst case. Unlike dynamic programming, the cost does not depend on the capacity.

## Run

    pytest

The tests compare the result with a brute force solution.
