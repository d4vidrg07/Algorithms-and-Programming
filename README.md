# Algorithms and Programming

Exercises and exams from the **Algorithms and Programming** course of my Computer Engineering degree at ULPGC (University of Las Palmas de Gran Canaria). The solutions are written in **Python**, and some optimization problems are modelled in **MiniZinc**.

The exercises are organized by topic rather than by week. Each one has its own folder with a README that explains the problem, my approach and how to run it.

## Exercises

### My solutions

| Topic | Exercise | What it practices |
|---|---|---|
| Lists | [Order crossover](lists/order-crossover) | Operator from genetic algorithms: slicing, circular traversal and list membership. |
| Strings | [Calibration sum](strings/calibration-sum) | Scanning strings from both ends and edge cases. |
| Sorting | [Quicksort](sorting/quicksort) | Divide and conquer, partition in place. |
| Sorting | [Playlist order](sorting/playlist-merge-sort) | Stable merge sort with a custom order. |
| Graphs | [DSatur colouring](graphs/dsatur-coloring) | Greedy heuristic for graph colouring. |
| Dynamic programming | [House robber](dynamic-programming/house-robber) | Tabulation, memoization and rebuilding the solution. |
| Dynamic programming | [House robber with a longer gap](dynamic-programming/house-robber-cooldown) | Adapting a recurrence to a new rule. |
| Dynamic programming | [0/1 knapsack](dynamic-programming/knapsack-01) | Two-dimensional table, memoization and rebuilding the solution. |
| Dynamic programming | [Knapsack with mandatory items](dynamic-programming/knapsack-mandatory-items) | Reducing a problem to one that is already solved. |
| Dynamic programming | [Counting teams](dynamic-programming/team-combinations) | Binomial coefficients with Pascal's triangle. |
| Branch and bound | [0/1 knapsack](branch-and-bound/knapsack) | Search tree, optimistic bound and pruning. |
| Branch and bound | [Knapsack with a maximum number of items](branch-and-bound/knapsack-max-items) | Adding a constraint as one more pruning rule. |
| Optimization (MiniZinc) | [House robber](minizinc/house-robber) | From a recurrence to a model with constraints. |
| Optimization (MiniZinc) | [Knapsack](minizinc/knapsack) | Capacity constraint and variable domains. |
| Optimization (MiniZinc) | [Kidney exchange](minizinc/kidney-exchange) | Assignment problem with `alldifferent`. |

The knapsack problem is solved with dynamic programming, branch and bound and constraints, so the three approaches can be compared.

### Study implementations, written with AI

I used these to study the algorithms of the course. The code was written or completed with the help of AI, so they are kept apart from my own solutions.

| Topic | Exercise | What it practices |
|---|---|---|
| Graphs | [Kruskal](graphs/kruskal-mst) | Minimum spanning tree, cycle detection with DFS. |
| Graphs | [Travelling salesman with Christofides](graphs/tsp-christofides) | Approximation algorithm with a guaranteed bound. |
| Optimization (MiniZinc) | [Maximum flow](minizinc/max-flow) | Network flow and conservation constraints. |
| Optimization (MiniZinc) | [Minimum cut](minizinc/minimum-cut) | Set variables and two goals in one objective. |

## Structure of each exercise

- `solve.py`, or a `.mzn` model in the MiniZinc exercises: the solution.
- `test_solve.py` or `test_model.py`: tests with `pytest`. Most of them compare the solution with a brute force version on small random cases.
- `main.py`: small script that reads the input and prints the result (when the exercise needs one).
- `README.md`: the problem in my own words, approach, example and complexity.

The two branch and bound exercises were completed with the help of AI. So were the tests, the CI setup and the documentation of the whole repository.

## Running the tests

    pip install -r requirements.txt
    ./run_all_tests.sh

To test one exercise, run `pytest` inside its folder. The MiniZinc tests are skipped if MiniZinc is not installed. GitHub Actions runs every test on each pull request.

## Related repositories

- [Python](https://github.com/d4vidrg07/Python): linked lists, object-oriented programming and exam exercises.
- [java-dsa](https://github.com/d4vidrg07/java-dsa): the same kind of data structures in Java.
