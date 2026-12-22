def quicksort(a, lo, hi):
    """Sort a[lo..hi] in place, in descending order."""
    if lo < hi:                          # 0 or 1 elements: nothing to do
        p = partition(a, lo, hi)         # the pivot ends in its final place, p
        quicksort(a, lo, p - 1)
        quicksort(a, p + 1, hi)


def partition(a, lo, hi):
    pivot = a[hi]                        # the pivot is the last element
    i, j = lo, hi - 1                    # i starts on the left, j next to the pivot
    while True:
        while i <= j and a[i] > pivot:   # skip what is already on the left side
            i += 1
        while i <= j and a[j] < pivot:   # skip what is already on the right side
            j -= 1
        if i >= j:                       # the indexes have met
            break
        a[i], a[j] = a[j], a[i]          # both were on the wrong side
        i += 1
        j -= 1
    a[i], a[hi] = a[hi], a[i]            # move the pivot between both sides
    return i
