# Travelling salesman with Christofides

> Study implementation: the code was written with the help of AI. See the [main README](../../README.md).

Visit every city once and go back to the start with a short tour. Finding the best tour is too slow for many cities, so this solution uses an approximation with a guarantee: the tour is never longer than 1.5 times the best one.

## Approach

1. Build the minimum spanning tree of the cities.
2. Take the nodes with an odd number of tree edges and join them in pairs at the lowest total cost.
3. Tree and pairs together give every node an even degree, so there is a circuit that uses each edge exactly once.
4. Follow that circuit and skip the cities already visited. By the triangle inequality, a shortcut is never longer than the detour.

The spanning tree, the matching and the Eulerian circuit come from `networkx`. `solve.py` combines them, and turns a maximum weight matching into a minimum cost one by inverting the weights.

## Example

For the corners of a 3 × 3 square the tour goes around the border and its length is 12, which is the best possible.

## Complexity

The matching is the slowest step: O(k³) for k odd nodes. The guarantee only holds when the distances respect the triangle inequality, as straight-line distances do.

## Run

    pip install networkx
    pytest

The tests compare the tour with the best one, found by brute force, on random maps of up to 7 cities.
