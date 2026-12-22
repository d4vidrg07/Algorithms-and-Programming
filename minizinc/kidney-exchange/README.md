# Kidney exchange

Several donors and the same number of recipients belong to four compatibility groups. Give each recipient one kidney so that the total compatibility is as high as possible, without using any pair with 0% compatibility.

This is an assignment problem. The groups and percentages are made up and have no medical meaning.

## Approach

- `match[i]` is the recipient assigned to donor `i`.
- `alldifferent(match)` makes sure that nobody receives two kidneys.
- A second constraint forbids the pairs with 0% compatibility.
- Objective: maximise the sum of the compatibilities, read from a table with the groups of donor and recipient.

If there is no valid assignment, the solver reports that the problem is unsatisfiable.

## Example

`example.dzn` has 4 pairs:

    Total compatibility: 345
    Match: [4, 2, 1, 3]

The Red donor gets only 45% with recipient 1, although recipient 3 would give 70%. Leaving recipient 3 for the Green donor (100%) is better for the group as a whole. Different assignments can have the same total, so another solver may print a different match.

## Run

    minizinc --solver gecode kidney_exchange.mzn example.dzn
    pytest

Needs [MiniZinc](https://www.minizinc.org/) with the Gecode solver. Tested with MiniZinc 2.8.2.
The tests compare the total with every possible assignment on small random cases.
