# Algorithms and Programming

Exercises and exams from the **Algorithms and Programming** course of my Computer Engineering degree at ULPGC (University of Las Palmas de Gran Canaria). All solutions are written in **Python**.

The exercises are organized by topic rather than by week. Each one has its own folder with a README that explains the problem, my approach and how to run it.

## Exercises

| Topic | Exercise | What it practices |
|---|---|---|
| Lists | [Order Crossover](lists/order-crossover) | Order crossover operator from genetic algorithms: slicing, circular traversal and list membership. |
| Strings | [Calibration sum](strings/calibration-sum) | Scanning strings from both ends, edge cases and unit tests with `pytest`. |

More exercises are added as the course progresses: graphs (BFS), backtracking (N queens), dynamic programming (knapsack) and past exams.

## Structure of each exercise

- `solve.py`: my solution.
- `test_solve.py`: tests with `pytest`.
- `main.py`: small script that reads the input and prints the result (when the exercise needs one).
- `README.md`: the problem in my own words, approach, example and complexity.

## Running the tests

    pip install -r requirements.txt
    ./run_all_tests.sh

To test one exercise, run `pytest` inside its folder. GitHub Actions runs every test on each pull request.

## Related repositories

- [Python](https://github.com/d4vidrg07/Python): linked lists, object-oriented programming and exam exercises.
- [java-dsa](https://github.com/d4vidrg07/java-dsa): the same kind of data structures in Java.
