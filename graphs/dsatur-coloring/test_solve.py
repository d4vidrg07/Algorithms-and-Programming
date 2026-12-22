import networkx as nx
import pytest

from solve import solve_dsat_coloring


def color(graph):
    nodes = sorted(graph.nodes())
    return dict(zip(nodes, solve_dsat_coloring(graph, nodes)))


def is_proper(graph, colors):
    return all(colors[u] != colors[v] for u, v in graph.edges())


def test_the_centre_of_a_star_goes_first():
    assert color(nx.star_graph(4)) == {0: 0, 1: 1, 2: 1, 3: 1, 4: 1}


@pytest.mark.parametrize("graph, colors_needed", [
    (nx.empty_graph(3), 1),
    (nx.path_graph(6), 2),
    (nx.cycle_graph(6), 2),
    (nx.cycle_graph(5), 3),
    (nx.complete_graph(5), 5),
    (nx.wheel_graph(7), 3),                 # centre + cycle of 6 nodes
    (nx.complete_bipartite_graph(3, 4), 2),
])
def test_known_graphs(graph, colors_needed):
    colors = color(graph)
    assert is_proper(graph, colors)
    assert len(set(colors.values())) == colors_needed


def test_optimal_on_random_bipartite_graphs():
    # DSatur is a heuristic, but it is exact on bipartite graphs
    for seed in range(40):
        graph = nx.bipartite.random_graph(6, 6, 0.4, seed=seed)
        colors = color(graph)
        assert is_proper(graph, colors)
        assert len(set(colors.values())) <= 2


def test_random_graphs_use_at_most_max_degree_plus_one_colors():
    for seed in range(40):
        graph = nx.gnp_random_graph(12, 0.5, seed=seed)
        colors = color(graph)
        assert is_proper(graph, colors)
        assert len(set(colors.values())) <= max(d for _, d in graph.degree()) + 1


def test_empty_graph():
    assert solve_dsat_coloring(nx.Graph(), []) == []
