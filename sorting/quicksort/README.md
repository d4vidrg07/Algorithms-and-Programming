# Quicksort

Sort a list in place, without creating a second list. There is an ascending version (`solve.py`) and a descending one (`solve_descending.py`).

## Approach

The last element is the pivot. Two indexes move towards each other from both ends and stop at elements that are on the wrong side, which are then swapped. When they meet, the pivot moves between both sides, so it is already in its final place. The same process is repeated on the left and on the right.

The descending version only swaps the two comparisons with the pivot.

## Example

`[7, 2, 9, 4, 5]` becomes `[2, 4, 5, 7, 9]`, or `[9, 7, 5, 4, 2]` in the descending version.

## Complexity

- Time: O(n log n) on average and O(n²) in the worst case. With the last element as pivot, a list that is already sorted is a worst case.
- Extra space: only the call stack, O(log n) on average and O(n) in the worst case.

## Run

    pytest

The tests compare both versions with Python's `sorted` on random lists with repeated values.
