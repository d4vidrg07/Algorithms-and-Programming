int: n;
int: capacity;
set of int: ITEMS = 1..n;
array[ITEMS] of int: value;
array[ITEMS] of int: weight;

% 1 if the item is taken, 0 if not
array[1..n] of var 0..1: taken;

constraint sum(i in 1..n)(weight[i] * taken[i]) <= capacity;

var int: total_value = sum(i in 1..n)(taken[i] * value[i]);

solve maximize total_value;

output["taken = \(taken)\nTotal value = \(total_value)\n"];
