def rob(items):
    """Best total when the two houses after a robbery must be left alone."""
    t = []

    def value(j):                       # 0 before the first house
        return t[j] if j >= 0 else 0

    for j in range(len(items)):
        skip = value(j-1)
        take = value(j-3) + items[j]
        t.append(max(skip, take))
    return t[-1]
