# House robber

A row of houses has a known amount of money in each one. Choose which ones to rob to get as much as possible, without ever robbing two neighbours. The result includes the chosen houses.

## Approach

With `v[n]` the money in house `n`, the best total up to that house is:

    t(n) = max(t(n-1), t(n-2) + v[n])

That is, either skip the house, or rob it and add the best total up to two houses before.

It is solved in two ways: filling a table from left to right (`solve_tabulation`), and with recursion plus a dictionary (`solve_memoization`). To find the houses, both walk back from the end: if the total changes at a house, that house was robbed.

## Example

`[2, 9, 2, 1, 4]` gives `13` with houses `[2, 5]` (numbered from 1).

## Complexity

O(n) time and O(n) extra space. The recursive version also uses O(n) calls, so very long streets would reach Python's recursion limit.

The list must have at least one house.

## Run

    pytest

The tests compare both versions with a brute force solution.
