"""Choose a sequence from two ordered spice lists to maximize its blend score.

Sample input (values are defined in the program): A = [[1, 10], [2, 8]], B = [[1, 7], [2, 9]], k = 3, H = 5
Sample output: 31
Time: O(n*m); space: O(n*m)
"""


def main():
    first = [[1, 10], [2, 8]]
    second = [[1, 7], [2, 9]]
    required_count = 3
    bonus = 5
    n = len(first)
    m = len(second)
    impossible = -(10**30)
    best_first = [[impossible] * (m + 1) for _ in range(n + 1)]
    best_second = [[impossible] * (m + 1) for _ in range(n + 1)]

    # Start with the first item from either list.
    best_first[1][0] = first[0][1]
    best_second[0][1] = second[0][1]

    for i in range(n + 1):
        for j in range(m + 1):
            if i > 0:
                if i > 1 and best_first[i - 1][j] != impossible:
                    value = first[i - 1][1]
                    if first[i - 1][0] == first[i - 2][0]:
                        value += bonus
                    best_first[i][j] = max(
                        best_first[i][j], best_first[i - 1][j] + value
                    )

                if best_second[i - 1][j] != impossible:
                    value = first[i - 1][1]
                    if j > 0 and first[i - 1][0] == second[j - 1][0]:
                        value += bonus
                    best_first[i][j] = max(
                        best_first[i][j], best_second[i - 1][j] + value
                    )

            if j > 0:
                if j > 1 and best_second[i][j - 1] != impossible:
                    value = second[j - 1][1]
                    if second[j - 1][0] == second[j - 2][0]:
                        value += bonus
                    best_second[i][j] = max(
                        best_second[i][j], best_second[i][j - 1] + value
                    )

                if best_first[i][j - 1] != impossible:
                    value = second[j - 1][1]
                    if i > 0 and first[i - 1][0] == second[j - 1][0]:
                        value += bonus
                    best_second[i][j] = max(
                        best_second[i][j], best_first[i][j - 1] + value
                    )

    answer = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if i + j == required_count:
                answer = max(answer, best_first[i][j], best_second[i][j])
    print(answer)


if __name__ == "__main__":
    main()
