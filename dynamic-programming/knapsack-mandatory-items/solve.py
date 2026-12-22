def knapsack(items, capacity):
    """Best value of a 0/1 knapsack. Each item is (value, weight)."""
    n = len(items)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        value, weight = items[i - 1]
        for w in range(capacity + 1):
            skip = table[i - 1][w]
            if weight <= w:
                take = table[i-1][w-weight] + value
                table[i][w] = max(skip, take)
            else:
                table[i][w] = skip

    return table[n][capacity]


def knapsack_mandatory(items, capacity):
    """Best value when some items must be taken. Each item is (value, weight, mandatory)."""
    fixed_value = 0
    optional = []
    for value, weight, mandatory in items:
        if mandatory:
            capacity -= weight
            fixed_value += value
        else:
            optional.append((value, weight))
    return fixed_value + knapsack(optional, capacity)
