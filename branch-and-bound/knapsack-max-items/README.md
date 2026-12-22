# Knapsack with a maximum number of items

The [branch and bound knapsack](../knapsack) with one more rule: at most K items can be taken.

## Approach

The search is the same and the new rule is one more reason to cut a branch: if a node has more than K items, it is discarded. The optimistic estimate ignores the limit. It is still valid, because it can only be too high, never too low.

## Example

Items `(10, 4) (12, 6) (9, 3) (7, 1)` with capacity 10:

| K | Best value | Items |
|---|---|---|
| 1 | 12 | 2 |
| 2 | 22 | 1, 2 |
| 3 | 28 | 2, 3, 4 |

The best solution for K = 3 does not contain the best one for K = 2, so adding items one by one would not work.

## Complexity

O(2ⁿ) nodes in the worst case, although branches with more than K items are never expanded.

## Run

    pytest

The tests compare the result with a brute force solution.
