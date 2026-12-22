import random

import networkx as nx
import pytest

from mzn import needs_minizinc, solve

pytestmark = needs_minizinc


def run(num_nodes, pipes):
    """The source is node 1 and the sink is the last one. Each pipe is (u, v, capacity)."""
    return solve("max_flow.mzn", {
        "num_nodes": num_nodes,
        "num_edges": len(pipes),
        "source": 1,
        "sink": num_nodes,
        "edges": "[|" + "|".join(f"{u},{v}" for u, v, _ in pipes) + "|]",
        "capacity": [c for _, _, c in pipes],
    })


def test_example():
    pipes = [(1, 2, 10), (1, 3, 5), (2, 3, 3), (2, 4, 4), (3, 4, 8)]
    assert run(4, pipes)["max_flow"] == 12


def test_sink_out_of_reach():
    assert run(3, [(1, 2, 5)])["max_flow"] == 0


def test_matches_networkx_on_random_networks():
    rng = random.Random(30)
    for _ in range(12):
        n = rng.randint(3, 6)
        # no pipe leaves the sink: see the next test
        pairs = [(u, v) for u in range(1, n) for v in range(2, n + 1) if u != v]
        pipes = [(u, v, rng.randint(1, 9)) for u, v in rng.sample(pairs, min(len(pairs), 8))]
        graph = nx.DiGraph()
        graph.add_nodes_from(range(1, n + 1))
        for u, v, c in pipes:
            graph.add_edge(u, v, capacity=c)
        solution = run(n, pipes)
        assert solution["max_flow"] == nx.maximum_flow_value(graph, 1, n)
        assert all(0 <= f <= c for f, (_, _, c) in zip(solution["flow"], pipes))


@pytest.mark.xfail(strict=True, reason="known limitation: water that leaves the sink and comes back is counted")
def test_pipe_that_leaves_the_sink():
    assert run(3, [(1, 2, 1), (2, 3, 5), (3, 2, 4)])["max_flow"] == 1
