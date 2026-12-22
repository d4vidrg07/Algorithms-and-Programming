import random

import networkx as nx

from solve import has_path, kruskal_mst


def test_rejects_the_edge_that_closes_a_cycle():
    edges = [("A", "B", 1), ("B", "C", 2), ("A", "C", 3)]
    assert kruskal_mst(["A", "B", "C"], edges) == ([("A", "B", 1), ("B", "C", 2)], 3, 6)


def test_ties_are_broken_by_name():
    edges = [("C", "B", 5), ("C", "A", 5), ("B", "A", 5)]
    mst, length, _ = kruskal_mst(["A", "B", "C"], edges)
    assert mst == [("A", "B", 5), ("A", "C", 5)]
    assert length == 10


def test_disconnected_graph_with_enough_edges():
    # 4 nodes and 3 edges, but D is isolated
    edges = [("A", "B", 1), ("B", "C", 1), ("A", "C", 1)]
    assert kruskal_mst(["A", "B", "C", "D"], edges) is None


def test_one_node():
    assert kruskal_mst(["A"], []) == ([], 0, 0)


def test_has_path():
    partial = {1: [2], 2: [1, 3], 3: [2], 4: []}
    assert has_path(partial, 1, 3)
    assert not has_path(partial, 1, 4)


def test_matches_networkx_on_random_graphs():
    rng = random.Random(15)
    connected = 0
    for seed in range(150):
        graph = nx.gnp_random_graph(rng.randint(2, 10), 0.5, seed=seed)
        edges = [(u, v, rng.randint(1, 20)) for u, v in graph.edges()]
        graph.add_weighted_edges_from(edges)
        result = kruskal_mst(list(graph), edges)
        if not nx.is_connected(graph):
            assert result is None
            continue
        connected += 1
        mst, length, total = result
        assert nx.is_tree(nx.Graph([(u, v) for u, v, _ in mst]))
        assert length == sum(w for _, _, w in mst) == nx.minimum_spanning_tree(graph).size("weight")
        assert total == graph.size("weight")
    assert connected > 50
