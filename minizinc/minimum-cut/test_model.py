import random
from itertools import combinations

import networkx as nx

from mzn import needs_minizinc, solve

pytestmark = needs_minizinc


def run(num_nodes, pipes):
    """The source is node 1 and the sink is the last one. Returns the set A."""
    solution = solve("minimum_cut.mzn", {
        "num_nodes": num_nodes,
        "num_edges": len(pipes),
        "source": 1,
        "sink": num_nodes,
        "edges": "[|" + "|".join(f"{u},{v}" for u, v, _ in pipes) + "|]",
        "capacity": [c for _, _, c in pipes],
    })
    nodes = set()
    for item in solution["A"]["set"]:       # single values and [first, last] ranges
        first, last = item if isinstance(item, list) else (item, item)
        nodes.update(range(first, last + 1))
    return nodes


def cut_capacity(pipes, A):
    return sum(c for u, v, c in pipes if u in A and v not in A)


def smallest_best_cut(num_nodes, pipes):
    """(capacity, number of nodes) of the best cut, by brute force."""
    middle = range(2, num_nodes)
    return min((cut_capacity(pipes, {1, *group}), 1 + size)
               for size in range(len(middle) + 1)
               for group in combinations(middle, size))


def test_example():
    pipes = [(1, 2, 10), (1, 3, 5), (2, 3, 3), (2, 4, 4), (3, 4, 8)]
    A = run(4, pipes)
    assert A == {1, 2}
    assert cut_capacity(pipes, A) == 12


def test_tie_keeps_fewer_nodes():
    assert run(3, [(1, 2, 5), (2, 3, 5)]) == {1}


def test_matches_brute_force_and_the_maximum_flow():
    rng = random.Random(31)
    for _ in range(12):
        n = rng.randint(3, 6)
        pairs = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1) if u != v]
        pipes = [(u, v, rng.randint(1, 9)) for u, v in rng.sample(pairs, min(len(pairs), 9))]
        A = run(n, pipes)
        assert 1 in A and n not in A
        assert (cut_capacity(pipes, A), len(A)) == smallest_best_cut(n, pipes)

        graph = nx.DiGraph()
        graph.add_nodes_from(range(1, n + 1))
        for u, v, c in pipes:
            graph.add_edge(u, v, capacity=c)
        assert cut_capacity(pipes, A) == nx.maximum_flow_value(graph, 1, n)
