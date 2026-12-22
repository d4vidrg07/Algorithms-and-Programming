def sort_playlist_by_flow(tracks, use_energy):
    """Return the titles sorted by energy (ascending, optional) and BPM (descending).

    Each track is (title, bpm, energy), or (title, bpm) when use_energy is False.
    """

    def goes_before(a, b):
        # the energy decides first
        if use_energy:
            energy_a = a[2]
            energy_b = b[2]
            if energy_a != energy_b:
                return energy_b > energy_a

        bpm_a = a[1]
        bpm_b = b[1]

        if bpm_a != bpm_b:
            return bpm_a > bpm_b

        # full tie: keep the one that was first, so the sort is stable
        return True

    # join two sorted lists
    def merge(left, right):
        result = []
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            if goes_before(left[i], right[j]):
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        # add whatever is left in either list
        result += left[i:]
        result += right[j:]
        return result

    # split in halves, sort each one and join them
    def merge_sort(items):
        if len(items) <= 1:
            return items
        middle = len(items) // 2
        left = merge_sort(items[:middle])
        right = merge_sort(items[middle:])
        return merge(left, right)

    titles = []
    for track in merge_sort(tracks):
        titles.append(track[0])
    return titles
