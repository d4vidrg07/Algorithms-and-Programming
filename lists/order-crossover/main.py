"""Reads both parents and the two cut points from standard input and prints the child.

Usage: python main.py < test1.txt
"""
import sys

from solve import order_crossover


def main():
    parent1, parent2, lower_bound, upper_bound = sys.stdin.read().split()
    child = order_crossover(
        [int(gene) for gene in parent1.split(",")],
        [int(gene) for gene in parent2.split(",")],
        int(lower_bound),
        int(upper_bound),
    )
    print(child)


if __name__ == "__main__":
    main()
