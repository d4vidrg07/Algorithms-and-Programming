# Minimum cut

> Study implementation: the code was written with the help of AI. See the [main README](../../README.md).

Separate a source from a sink by cutting pipes with the lowest possible total capacity. If there is a tie, keep as few nodes as possible on the side of the source.

The same question appears in security: which connections have to be removed so that an attacker cannot get from one machine to another?

## Approach

- One set variable, `A`, with the nodes that stay with the source. The source is in it and the sink is not.
- The cost is the capacity of the pipes that go from `A` to the other side. Pipes in the opposite direction do not count.
- Two goals in one objective: `cut_capacity * K + card(A)`. `K` is larger than any possible number of nodes, so the size of `A` only matters on a tie.

## Example

With the same network as in [maximum flow](../max-flow):

    Nodes with the source: [1, 2]
    Capacity of the cut: 12

The cut pipes are `1→3 (5)`, `2→3 (3)` and `2→4 (4)`. The capacity is the same as the maximum flow.

## Run

    minizinc --solver gecode minimum_cut.mzn example.dzn
    pytest

Needs [MiniZinc](https://www.minizinc.org/) with the Gecode solver. Tested with MiniZinc 2.8.2.
The tests compare the cut with every possible one, and its capacity with the maximum flow given by `networkx`.
