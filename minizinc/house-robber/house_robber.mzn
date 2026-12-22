int: n;
array[1..n] of int: value;

% 1 if the house is robbed, 0 if not
array[1..n] of var 0..1: taken;

% two neighbours can never be robbed together
constraint forall(i in 1..n-1)(taken[i] + taken[i+1] <= 1);

var int: total_value = sum(i in 1..n)(taken[i] * value[i]);

solve maximize total_value;

output["taken = \(taken)\nTotal value = \(total_value)\n"];
