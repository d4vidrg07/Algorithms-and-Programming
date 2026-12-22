# Maximum flow

> Study implementation: the model was started by me and completed with the help of AI. See the [main README](../../README.md).

Send as much water as possible from a source to a sink through pipes with limited capacity. The same model describes traffic or data networks.

## Approach

- One variable per pipe with the water that goes through it, between 0 and the capacity.
- Conservation: in every node except the source and the sink, what comes in is equal to what goes out.
- Objective: maximise the water that arrives at the sink.

## Example

`example.dzn` has 4 nodes and the pipes `1→2 (10)`, `1→3 (5)`, `2→3 (3)`, `2→4 (4)` and `3→4 (8)`. The maximum flow is 12: both pipes that arrive at node 4 are full. The [minimum cut](../minimum-cut) of the same network also has capacity 12, as the max-flow min-cut theorem says.

## Known limitation

The model expects that no pipe leaves the sink. If one does, water can go around in circles through the sink and is counted again. One test, marked as an expected failure, describes this case. Subtracting the water that leaves the sink would fix it.

## Run

    minizinc --solver gecode max_flow.mzn example.dzn
    pytest

Needs [MiniZinc](https://www.minizinc.org/) with the Gecode solver. Tested with MiniZinc 2.8.2.
The tests compare the result with `networkx` on small random networks.
