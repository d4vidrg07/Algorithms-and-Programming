# House robber with a longer gap

Variation of the [house robber](../house-robber): after robbing a house, the next two must be left alone.

## Approach

Only one number of the recurrence changes. If house `n` is robbed, the previous one can be at most `n-3`:

    t(n) = max(t(n-1), t(n-3) + v[n])

`value(j)` returns 0 before the first house, so the start of the street needs no special case.

## Example

`[5, 1, 1, 5]` gives `10`, but `[5, 1, 5]` gives `5`, because those two houses are too close.

## Complexity

O(n) time and O(n) extra space. The list must have at least one house.

## Run

    pytest

The tests compare the result with a brute force solution.
