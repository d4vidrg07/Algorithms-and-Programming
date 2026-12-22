# Playlist order with merge sort

Order the songs of a playlist so that the energy goes up and, among songs with the same energy, the faster ones (more beats per minute) go first. If there is no energy data, only the BPM counts.

## Approach

A merge sort written by hand: split the list in halves until each part has one song, then merge the sorted halves. All the ordering rules are in one function, `goes_before(a, b)`, so another order only needs changes there.

On a full tie `goes_before` keeps the song of the left half, which makes the sort stable.

## Example

    ("Intro", 90, 20), ("Peak", 130, 90), ("Warm", 118, 40), ("Groove", 124, 40)

gives `["Intro", "Groove", "Warm", "Peak"]`. Groove and Warm have the same energy, and Groove is faster.

## Complexity

- Time: O(n log n) in every case.
- Extra space: O(n) for the merged lists.

## Run

    pytest

The tests compare the result with Python's `sorted`, which is also stable.
