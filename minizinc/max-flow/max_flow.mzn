int: num_nodes;                          % nodes of the network
int: num_edges;                          % pipes of the network

1..num_nodes: source;                    % where the water comes from
1..num_nodes: sink;                      % where the water has to arrive

array[1..num_edges, 1..2] of int: edges; % origin and end of each pipe
array[1..num_edges] of int: capacity;    % capacity of each pipe

var int: max_flow;                       % water that reaches the sink
array[1..num_edges] of var int: flow;    % water that goes through each pipe

% 1. the flow is not negative and does not exceed the capacity
constraint forall(e in 1..num_edges)(flow[e] >= 0 /\ flow[e] <= capacity[e]);

% 2. no water appears or disappears: in every node that is not the source or
%    the sink, what comes in is equal to what goes out
constraint forall(v in 1..num_nodes where v != source /\ v != sink)(
  sum(e in 1..num_edges where edges[e,2] = v)(flow[e]) =
  sum(e in 1..num_edges where edges[e,1] = v)(flow[e]));

% 3. max_flow is the water that arrives at the sink
constraint max_flow = sum(e in 1..num_edges where edges[e,2] = sink)(flow[e]);

solve maximize max_flow;

output ["Maximum flow: \(max_flow)\nFlow: \(flow)\n"];
