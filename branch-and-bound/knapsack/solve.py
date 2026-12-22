class Node:
    def __init__(self, index, taken, value, room, estimate):
        self.index = index          # next item to decide
        self.taken = taken          # numbers of the items taken, starting at 1
        self.value = value          # value collected so far
        self.room = room            # capacity left
        self.estimate = estimate    # best value this branch could still reach


def solve(items, capacity):
    """Return (best value, numbers of the chosen items). Each item is (value, weight)."""
    best_value = 0
    best_taken = []
    total = 0

    for value, weight in items:
        total += value

    # at the start the estimate is optimistic: every item is taken
    stack = [Node(0, [], 0, capacity, total)]

    while stack:
        node = stack.pop()
        # prune: this branch cannot beat the best solution
        if node.estimate <= best_value:
            continue

        # prune: the items do not fit
        if node.room < 0:
            continue

        if node.value > best_value:
            best_value = node.value
            best_taken = node.taken

        # leaf: there are no more items to decide
        if node.index == len(items):
            continue

        value, weight = items[node.index]

        # skip the item: its value is taken off the estimate
        stack.append(Node(node.index + 1,
                          node.taken,
                          node.value,
                          node.room,
                          node.estimate - value))

        # take the item: it uses room and the estimate stays the same
        stack.append(Node(node.index + 1,
                          node.taken + [node.index + 1],
                          node.value + value,
                          node.room - weight,
                          node.estimate))

    return best_value, best_taken
