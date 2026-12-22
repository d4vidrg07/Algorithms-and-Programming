import random
from itertools import permutations

import pytest

from solve import build_complete_graph, min_cost_matching, solve_tsp_christofides, tour_length


def random_cities(rng, n):
    return [(rng.randint(0, 50), rng.randint(0, 50)) for _ in range(n)]


def best_tour_length(graph):
    first, *rest = graph.nodes()
    return min(tour_length(graph, [first, *order, first]) for order in permutations(rest))


def best_matching_cost(graph, nodes):
    if not nodes:
        return 0
    first, *rest = nodes
    return min(graph[first][other]["weight"]
               + best_matching_cost(graph, [n for n in rest if n != other])
               for other in rest)


def test_square_is_solved_exactly():
    tour, length = solve_tsp_christofides(build_complete_graph([(0, 0), (0, 3), (3, 3), (3, 0)]))
    assert length == pytest.approx(12)
    assert tour[0] == tour[-1] == 1


def test_one_and_two_cities():
    assert solve_tsp_christofides(build_complete_graph([(5, 5)])) == ([1], 0)
    assert solve_tsp_christofides(build_complete_graph([(0, 0), (3, 4)])) == ([1, 2, 1], 10)


def test_matching_is_the_cheapest_one():
    rng = random.Random(20)
    for _ in range(60):
        graph = build_complete_graph(random_cities(rng, 6))
        pairs = min_cost_matching(graph, list(graph))
        assert sorted(node for pair in pairs for node in pair) == [1, 2, 3, 4, 5, 6]
        cost = sum(graph[u][v]["weight"] for u, v in pairs)
        assert cost == pytest.approx(best_matching_cost(graph, list(graph)))


def test_tour_is_valid_and_at_most_1_5_times_the_best_one():
    rng = random.Random(21)
    for _ in range(80):
        n = rng.randint(3, 7)
        graph = build_complete_graph(random_cities(rng, n))
        tour, length = solve_tsp_christofides(graph)
        assert sorted(tour[:-1]) == list(range(1, n + 1))
        assert tour[0] == tour[-1] == 1
        assert length <= 1.5 * best_tour_length(graph) + 1e-9
