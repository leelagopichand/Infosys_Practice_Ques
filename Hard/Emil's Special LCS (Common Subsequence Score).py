"""Find the best common subsequence score, tracking the number of 'e' characters.

Sample input (values are defined in the program): s1 = "abcdee", s2 = "eeabcd"
Sample output: 4
Time: O(n*m*min(n, m)); space: O(n*m*min(n, m))
"""


def main():
    first = "abcdee"
    second = "eeabcd"
    n = len(first)
    m = len(second)
    maximum_e_count = min(n, m)
    impossible = -1
    dp = [
        [[impossible] * (maximum_e_count + 1) for _ in range(m + 1)]
        for _ in range(n + 1)
    ]

    for i in range(n + 1):
        for j in range(m + 1):
            dp[i][j][0] = 0

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            for e_count in range(maximum_e_count + 1):
                dp[i][j][e_count] = max(
                    dp[i - 1][j][e_count], dp[i][j - 1][e_count]
                )
                if first[i - 1] != second[j - 1]:
                    continue
                if first[i - 1] == "e":
                    if e_count > 0 and dp[i - 1][j - 1][e_count - 1] != impossible:
                        dp[i][j][e_count] = max(
                            dp[i][j][e_count],
                            dp[i - 1][j - 1][e_count - 1] + 1,
                        )
                elif dp[i - 1][j - 1][e_count] != impossible:
                    dp[i][j][e_count] = max(
                        dp[i][j][e_count], dp[i - 1][j - 1][e_count] + 1
                    )

    best_score = 0
    for e_count in range(1, maximum_e_count + 1):
        length = dp[n][m][e_count]
        if length != impossible:
            best_score = max(best_score, length * e_count)
    print(best_score)


if __name__ == "__main__":
    main()
