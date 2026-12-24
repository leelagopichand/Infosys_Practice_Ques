"""Dynamic programming for the fabric weaving beauty score.

Sample input (values are defined in the program): A = [1, 2, 1, 1], B = [1, 2, 3, 1, 1], H = 4
Sample output: the two DP tables are printed, followed by the maximum score 20.
Time: O(n*m); space: O(n*m)
"""


def main():
    first = [1, 2, 1, 1]
    second = [1, 2, 3, 1, 1]
    height = 4
    n = len(first)
    m = len(second)
    dp_first = [[0] * (m + 1) for _ in range(n + 1)]
    dp_second = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        for j in range(m + 1):
            # Extend the first sequence with its previous value.
            if i > 1:
                bonus = height if first[i - 1] == first[i - 2] else 0
                dp_first[i][j] = max(dp_first[i][j], dp_first[i - 1][j] + bonus)
            # Switch from the second sequence to the first.
            if i > 0 and j > 0:
                bonus = height if first[i - 1] == second[j - 1] else 0
                dp_first[i][j] = max(dp_first[i][j], dp_second[i - 1][j] + bonus)

            # Extend the second sequence with its previous value.
            if j > 1:
                bonus = height if second[j - 1] == second[j - 2] else 0
                dp_second[i][j] = max(dp_second[i][j], dp_second[i][j - 1] + bonus)
            # Switch from the first sequence to the second.
            if i > 0 and j > 0:
                bonus = height if second[j - 1] == first[i - 1] else 0
                dp_second[i][j] = max(dp_second[i][j], dp_first[i][j - 1] + bonus)

    # Keep the original table output, including its trailing spaces.
    for table in (dp_first, dp_second):
        for row in table:
            print("".join(f"{value} " for value in row))
        if table is dp_first:
            print()
    print(max(dp_first[n][m], dp_second[n][m]))


if __name__ == "__main__":
    main()
