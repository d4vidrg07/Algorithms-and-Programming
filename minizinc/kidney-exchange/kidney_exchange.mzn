include "alldifferent.mzn";

% number of donors, and also of recipients
int: n;
set of int: PARTICIPANTS = 1..n;

% compatibility group of each person
enum GROUP = {Blue, Orange, Green, Red};

% compatibility (%) between a donor group (row) and a recipient group (column)
array[GROUP, GROUP] of int: compatibility = [|
  100,  60,  25,   0| % Blue
   60, 100,   0,  45| % Orange
   25,   0, 100,  70| % Green
    0,  45,  70, 100  % Red
|];

array[PARTICIPANTS] of GROUP: donor_groups;
array[PARTICIPANTS] of GROUP: recipient_groups;

% match[i] = recipient assigned to donor i
array[1..n] of var 1..n: match;

% every recipient gets exactly one kidney
constraint alldifferent(match);

% pairs with 0% compatibility are forbidden
constraint forall(i in 1..n)(
  compatibility[donor_groups[i], recipient_groups[match[i]]] > 0);

var int: total_compatibility = sum(i in 1..n)(
  compatibility[donor_groups[i], recipient_groups[match[i]]]);

solve maximize total_compatibility;

output["Total compatibility: \(total_compatibility)\nMatch: \(match)\n"];
