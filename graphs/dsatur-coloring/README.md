# Graph colouring with DSatur

Give a colour to every node of a graph so that two connected nodes never have the same one, using few colours. It is the same problem as giving time slots to exams that share students.

## Approach

DSatur is a greedy heuristic. In each step it colours the most constrained node:

1. the one whose neighbours already have the most different colours (its saturation),
2. on a tie, the one with the most neighbours,
3. on another tie, the first one in the given order.

The node gets the smallest colour that no neighbour uses.

The number of colours is not always the minimum. It is the minimum for bipartite graphs, and it never uses more than the maximum degree plus one.

## Example

In a wheel with a centre and a rim of 6 nodes, the centre goes first because it has the highest degree, and the rim alternates two more colours: 3 in total.

## Complexity

There are V steps, and in each one the saturation of the remaining nodes is calculated again. That gives O(V² · d) time for V nodes and maximum degree d, and O(V) extra space. Keeping the saturation up to date in a priority queue would be faster.

## Run

    pip install networkx
    pytest

The graph is a `networkx` graph, but only its nodes and neighbours are used.
