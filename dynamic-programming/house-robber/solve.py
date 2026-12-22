# Recurrence, with v[n] the money in house n:
#
#    t(n) = max(t(n-1), t(n-2) + v[n])
#    t(n) = 0    if n < 0


def solve_tabulation(items):
    """Return (best total, numbers of the robbed houses starting at 1)."""
    table = []
    taken = []

    # best total up to house j; 0 before the first house, so that
    # table[-1] is never read by mistake
    def value(j):
        if j < 0:
            return 0
        return table[j]

    def fill_table():
        for j in range(len(items)):
            skip = value(j-1)
            rob = value(j-2) + items[j]
            table.append(max(skip, rob))

    # walk the table backwards: if the total changed at j, house j was robbed
    def fill_taken():
        j = len(items) - 1
        while j >= 0:
            if value(j) != value(j-1):
                taken.append(j+1)
                j -= 2
            else:
                j -= 1
        taken.reverse()

    fill_table()
    fill_taken()
    return table[-1], taken


def solve_memoization(items):
    """Same result as solve_tabulation, with recursion and a dictionary."""
    mem = {}
    taken = []

    def t(n):
        if n < 0:
            return 0
        if n in mem:
            return mem[n]
        mem[n] = max(t(n-1), t(n-2) + items[n])
        return mem[n]

    def fill_taken():
        j = len(items) - 1
        while j >= 0:
            if t(j) != t(j-1):
                taken.append(j+1)
                j -= 2
            else:
                j -= 1
        taken.reverse()

    n = len(items) - 1
    max_benefit = t(n)
    fill_taken()
    return max_benefit, taken
