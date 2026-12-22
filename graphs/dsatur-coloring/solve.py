def solve_dsat_coloring(graph, order_nodes):
    """Colour a networkx graph with the DSatur heuristic.

    Returns the colour (0, 1, 2...) of each node, in the order of order_nodes.
    """
    # nodes_colors[v] = colour of node v (None = not coloured yet)
    nodes_colors = {}
    for node in order_nodes:
        nodes_colors[node] = None

    # saturation: how many different colours the neighbours of u already have
    def saturation(u):
        colors = set()
        for v in graph.neighbors(u):
            if nodes_colors[v] != None:
                colors.add(nodes_colors[v])
        return len(colors)

    # next node: highest saturation, then highest degree, then first in order_nodes
    def choose_node():
        best = None
        for v in order_nodes:
            if nodes_colors[v] != None:
                continue
            elif best == None:
                best = v
            elif saturation(v) > saturation(best):
                best = v
            elif saturation(v) == saturation(best) and len(list(graph.neighbors(v))) > len(list(graph.neighbors(best))):
                best = v
        return best

    # smallest colour that no neighbour uses
    def choose_color(u):
        used = set()
        for v in graph.neighbors(u):
            used.add(nodes_colors[v])
        c = 0
        while c in used:
            c += 1
        return c

    for _ in range(len(order_nodes)):
        u = choose_node()
        nodes_colors[u] = choose_color(u)

    return [nodes_colors[node] for node in order_nodes]
