# Counting teams with Pascal's triangle

How many different teams of k people can be made from a group of n? And how many of them include one given person?

## Approach

The answer to the first question is the binomial coefficient C(n, k). Instead of using factorials, the table follows Pascal's rule: a team either includes the last person or does not, so

    C(i, j) = C(i-1, j-1) + C(i-1, j)

Only the columns up to k are stored, because the rest are never needed.

For the second question, one place is already taken. It is the same problem with n-1 people and k-1 places.

## Example

With 5 people there are 10 teams of 2, and 4 of them include one given person.

## Complexity

O(n · k) time and space.

## Run

    pytest

The tests compare the results with `math.comb` and with a list of every possible team.
