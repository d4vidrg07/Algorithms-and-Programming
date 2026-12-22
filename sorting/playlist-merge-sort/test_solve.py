import random

from solve import sort_playlist_by_flow


def test_energy_ascending_and_bpm_descending():
    tracks = [("Intro", 90, 20), ("Peak", 130, 90), ("Warm", 118, 40), ("Groove", 124, 40)]
    assert sort_playlist_by_flow(tracks, True) == ["Intro", "Groove", "Warm", "Peak"]


def test_without_energy_only_the_bpm_counts():
    tracks = [("a", 100), ("b", 140), ("c", 120)]
    assert sort_playlist_by_flow(tracks, False) == ["b", "c", "a"]


def test_full_ties_keep_the_original_order():
    tracks = [("x", 100, 10), ("y", 100, 10), ("z", 100, 10)]
    assert sort_playlist_by_flow(tracks, True) == ["x", "y", "z"]


def test_empty_and_single():
    assert sort_playlist_by_flow([], True) == []
    assert sort_playlist_by_flow([("a", 1, 1)], True) == ["a"]


def test_matches_the_built_in_sort():
    # sorted() is stable too, so the order must be exactly the same
    rng = random.Random(2)
    for _ in range(200):
        tracks = [(str(i), rng.randint(1, 5), rng.randint(1, 3)) for i in range(rng.randint(0, 25))]
        expected = [t[0] for t in sorted(tracks, key=lambda t: (t[2], -t[1]))]
        assert sort_playlist_by_flow(tracks, True) == expected


def test_does_not_change_the_input():
    tracks = [("a", 1, 2), ("b", 1, 1)]
    sort_playlist_by_flow(tracks, True)
    assert tracks == [("a", 1, 2), ("b", 1, 1)]
