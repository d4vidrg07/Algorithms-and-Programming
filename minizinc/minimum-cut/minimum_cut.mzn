int: num_nodes;                          % nodes of the network
int: num_edges;                          % pipes of the network
int: source;
int: sink;
array[1..num_edges, 1..2] of int: edges; % origin and end of each pipe
array[1..num_edges] of int: capacity;

var set of 1..num_nodes: A;              % nodes that stay with the source

% capacity of the pipes that go from A to the rest of the nodes
var int: cut_capacity = sum(e in 1..num_edges)(
  capacity[e] * bool2int(edges[e,1] in A /\ not (edges[e,2] in A)));

constraint source in A;
constraint not (sink in A);

% first the capacity and, on a tie, fewer nodes in A
int: K = num_nodes + 1;
solve minimize cut_capacity * K + card(A);

output ["Nodes with the source: \([i | i in 1..num_nodes where i in fix(A)])\n",
        "Capacity of the cut: \(cut_capacity)\n"];
