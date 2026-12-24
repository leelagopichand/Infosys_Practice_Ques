"""Minimize each row's tiling cost using one-cell and two-cell tiles.

Sample input (values are defined in the program): the 3x3 vineyard matrix, costA = 30, costB = 10.
Sample output: DP rows [0, 24, 10, 34], [0, 30, 10, 27], [0, 25, 10, 34], then total cost 95.
Time: O(n*m); space: O(m)
"""


def main():
    vineyard = [
        [6, 0, 5],
        [0, 10, 13],
        [5, 5, 6],
    ]
    cost_a = 30
    cost_b = 10
    total_cost = 0
    largest_long = 2**63 - 1

    for row in vineyard:
        best = [largest_long] * (len(row) + 1)
        best[0] = 0
        for width in range(1, len(row) + 1):
            best[width] = min(best[width], best[width - 1] + cost_a - row[width - 1])
            if width > 1:
                best[width] = min(best[width], best[width - 2] + cost_b)
        print(best)
        total_cost += best[len(row)]
    print(total_cost)


if __name__ == "__main__":
    main()
