class Node:
    def __init__(self, index, taken, value, room, estimate):
        self.index = index          # next item to decide
        self.taken = taken          # numbers of the items taken, starting at 1
        self.value = value          # value collected so far
        self.room = room            # capacity left
        self.estimate = estimate    # best value this branch could still reach


def solve(items, capacity, K):
    """0/1 knapsack with at most K items. Each item is (value, weight)."""
    best_value = 0
    best_taken = []
    total = 0
    for value, weight in items:
        total += value

    stack = [Node(0, [], 0, capacity, total)]
    while stack:
        node = stack.pop()

        if node.room < 0:                 # prune: the items do not fit
            continue

        if len(node.taken) > K:           # prune: too many items
            continue

        if node.estimate <= best_value:   # prune: it cannot beat the best solution
            continue

        if node.value > best_value:
            best_value = node.value
            best_taken = node.taken

        if node.index == len(items):      # leaf
            continue

        value, weight = items[node.index]
        # skip the item
        stack.append(Node(node.index + 1, node.taken, node.value,
                          node.room, node.estimate - value))
        # take the item
        stack.append(Node(node.index + 1, node.taken + [node.index + 1],
                          node.value + value, node.room - weight, node.estimate))

    return best_value, best_taken
