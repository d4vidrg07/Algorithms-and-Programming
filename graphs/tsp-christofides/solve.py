import networkx as nx


def build_complete_graph(cities):
    """Connect every pair of cities. The weight is the straight-line distance."""
    graph = nx.Graph()
    for i in range(len(cities)):
        graph.add_node(i + 1)
        for j in range(i):
            xi, yi = cities[i]
            xj, yj = cities[j]
            graph.add_edge(i + 1, j + 1, weight=((xi - xj) ** 2 + (yi - yj) ** 2) ** 0.5)
    return graph


def tour_length(graph, tour):
    total = 0
    for i in range(len(tour) - 1):
        total += graph[tour[i]][tour[i + 1]]["weight"]
    return total


def min_cost_matching(graph, nodes):
    """Split an even number of nodes into pairs with the lowest total cost."""
    # max_weight_matching looks for the maximum, so the weights are turned
    # around: the cheapest edge becomes the heaviest one
    largest = 0
    for i in range(len(nodes)):
        for j in range(i):
            largest = max(largest, graph[nodes[i]][nodes[j]]["weight"])

    inverted = nx.Graph()
    for i in range(len(nodes)):
        for j in range(i):
            weight = graph[nodes[i]][nodes[j]]["weight"]
            inverted.add_edge(nodes[i], nodes[j], weight=largest + 1 - weight)
    return nx.max_weight_matching(inverted, maxcardinality=True)


def solve_tsp_christofides(graph, first_node=1):
    """Return (tour, length). The tour starts and ends at first_node."""
    if graph.number_of_nodes() == 1:
        return [first_node], 0

    # 1) minimum spanning tree
    tree = nx.minimum_spanning_tree(graph)

    # 2) pair up the nodes with odd degree at the lowest cost
    odd_nodes = [node for node in tree.nodes() if tree.degree(node) % 2 == 1]
    pairs = min_cost_matching(graph, odd_nodes)

    # 3) tree + pairs: now every node has even degree
    multigraph = nx.MultiGraph(tree)
    for u, v in pairs:
        multigraph.add_edge(u, v)

    # 4) Eulerian circuit, skipping the cities that were already visited
    tour = []
    for u, v in nx.eulerian_circuit(multigraph, source=first_node):
        if u not in tour:
            tour.append(u)
    tour.append(first_node)
    return tour, tour_length(graph, tour)
