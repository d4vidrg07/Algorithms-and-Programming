from collections import namedtuple

import numpy as np

Item = namedtuple("Item", ["index", "value", "weight"])


def solve_tabulation(items, capacity):
    """Return (best value, indexes of the chosen items)."""
    taken = []
    n = len(items)
    table = np.zeros((len(items)+1, capacity+1), dtype=int)

    # table[i][w] = best value with the first i items and capacity w
    def fill_table():
        for i in range(1, n+1):
            index, value, weight = items[i-1]
            for w in range(capacity + 1):
                skip = table[i-1][w]
                if weight <= w:
                    take = table[i-1][w - weight] + value
                    table[i][w] = max(take, skip)
                else:
                    table[i][w] = skip

    # walk back from the last cell: if the value changes, the item was taken
    def fill_taken():
        w = capacity
        for i in range(n, 0, -1):
            if table[i-1][w] != table[i][w]:
                taken.append(items[i-1].index)
                w -= items[i-1].weight
        taken.reverse()

    fill_table()
    fill_taken()
    return table[n][capacity], taken


def solve_memoization(items, capacity):
    """Same result as solve_tabulation, with recursion and a dictionary."""
    taken = []
    mem = {}

    # t(n, w) = best value with the items 0..n and capacity w
    def t(n, w):
        if n < 0 or w == 0:
            return 0
        if (n, w) in mem:
            return mem[(n, w)]
        skip = t(n-1, w)
        if items[n].weight <= w:
            take = t(n-1, w - items[n].weight) + items[n].value
        else:
            take = 0
        mem[(n, w)] = max(skip, take)
        return mem[(n, w)]

    def fill_taken():
        w = capacity
        for n in range(len(items) - 1, -1, -1):
            if t(n, w) != t(n-1, w):
                taken.append(items[n].index)
                w -= items[n].weight
        taken.reverse()

    n = len(items)-1
    max_benefit = t(n, capacity)
    fill_taken()
    return max_benefit, taken
