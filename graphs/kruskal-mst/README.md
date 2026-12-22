# Minimum spanning tree with Kruskal

> Study implementation: the code was written with the help of AI. See the [main README](../../README.md).

Connect every node of a network with the least cable: choose the edges with the lowest total weight that keep the graph connected.

## Approach

1. Sort the edges by weight. Ties are broken by the names of the nodes, so the result is always the same.
2. Take the edges in that order. Before accepting one, a depth-first search over the edges already accepted checks whether its two ends are connected. If they are, the edge would close a cycle and is rejected.
3. A tree with N nodes has N-1 edges. If fewer edges were accepted, the graph is not connected and the function returns `None`.

## Example

With the edges `A-B 1`, `B-C 2` and `A-C 3`, the first two are accepted and `A-C` is rejected because `A` and `C` are already connected through `B`. The tree has length 3, out of 6 for all the edges.

## Complexity

Sorting takes O(E log E). There is one search per edge, and each search takes O(V²) in the worst case because the visited nodes are kept in a list, so the total is O(E log E + E · V²). A set for the visited nodes would lower each search to O(V), and a union-find structure is the usual way to avoid the searches completely.

## Run

    pip install networkx
    pytest

`solve.py` does not use any library. `networkx` is only used in the tests, to compare the results on random graphs.
