# Algorithms and Programming

My Python exercises for the Algorithms and Programming course, second year of Computer Engineering at ULPGC (Las Palmas de Gran Canaria). There are only two for now, sorted by topic.

## Exercises

| Topic | Exercise | What it does |
|---|---|---|
| Lists | [Order Crossover](lists/order-crossover) | Mixes two lists into a new one, as genetic algorithms do. |
| Strings | [Calibration sum](strings/calibration-sum) | Adds up the first and last digit of each string. |

Next I want to add BFS, N queens, knapsack and some past exams.

## What's in each folder

- `solve.py`: my solution.
- `test_solve.py`: tests with `pytest`.
- `main.py`: small script that reads the input and prints the result (when the exercise needs one).
- `README.md`: what the problem is and how I solved it.

## Running the tests

    pip install -r requirements.txt
    ./run_all_tests.sh

To test one exercise, run `pytest` inside its folder. GitHub Actions runs every test on each pull request.

I also have repositories with [Python](https://github.com/d4vidrg07/Python) and [Java](https://github.com/d4vidrg07/java-dsa) exercises from other courses.
