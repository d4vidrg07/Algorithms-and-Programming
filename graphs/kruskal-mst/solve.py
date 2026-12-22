def has_path(partial, origin, target):
    """DFS with a stack. partial maps each node to the list of its neighbours."""
    stack = [origin]
    visited = [origin]
    while stack:
        node = stack.pop()
        if node == target:
            return True
        for neighbour in partial[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                stack.append(neighbour)
    return False


def kruskal_mst(nodes, edges):
    """Minimum spanning tree of an undirected graph. Each edge is (u, v, weight).

    Returns (tree edges, length of the tree, length of all the edges),
    or None if the graph is not connected.
    """
    # 1) edges as (weight, a, b) with a <= b, and total length
    ordered = []
    total_length = 0
    for u, v, w in edges:
        a = min(u, v)
        b = max(u, v)
        ordered.append((w, a, b))
        total_length = total_length + w

    # 2) sort by (weight, a, b)
    ordered.sort()

    # 3) partial graph: at the start no node has neighbours
    partial = {}
    for n in nodes:
        partial[n] = []

    mst = []
    mst_length = 0

    # 4) from the lightest edge to the heaviest
    for w, a, b in ordered:
        if not has_path(partial, a, b):         # accept it if it does NOT close a cycle
            partial[a].append(b)
            partial[b].append(a)
            mst.append((a, b, w))
            mst_length = mst_length + w

    # 5) a tree with N nodes has N-1 edges; with fewer, the graph is not connected
    if len(mst) != len(nodes) - 1:
        return None

    return mst, mst_length, total_length
