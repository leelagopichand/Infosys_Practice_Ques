"""Choose fish from two tanks in order to maximize consecutive-pair scores.

Sample input (values are defined in the program): A = [1, 2], B = [2, 3]
Sample output: 30
Time: O(n*m); space: O(n*m)
"""


def main():
    first = [1, 2]
    second = [2, 3]
    scores = [
        [0, 10, 1],
        [1, 0, 10],
        [10, 1, 10],
    ]
    impossible = -10**30
    dp = [[[impossible] * 2 for _ in range(len(second) + 1)]
          for _ in range(len(first) + 1)]

    # The first fish may come from either tank; it does not earn a pair score.
    dp[1][0][0] = 0
    dp[0][1][1] = 0
    for i in range(len(first) + 1):
        for j in range(len(second) + 1):
            if i > 0:
                if i > 1 and dp[i - 1][j][0] != impossible:
                    pair_score = scores[first[i - 2] - 1][first[i - 1] - 1]
                    dp[i][j][0] = max(dp[i][j][0], dp[i - 1][j][0] + pair_score)
                if j > 0 and dp[i - 1][j][1] != impossible:
                    pair_score = scores[second[j - 1] - 1][first[i - 1] - 1]
                    dp[i][j][0] = max(dp[i][j][0], dp[i - 1][j][1] + pair_score)

            if j > 0:
                if i > 0 and dp[i][j - 1][0] != impossible:
                    pair_score = scores[first[i - 1] - 1][second[j - 1] - 1]
                    dp[i][j][1] = max(dp[i][j][1], dp[i][j - 1][0] + pair_score)
                if j > 1 and dp[i][j - 1][1] != impossible:
                    pair_score = scores[second[j - 2] - 1][second[j - 1] - 1]
                    dp[i][j][1] = max(dp[i][j][1], dp[i][j - 1][1] + pair_score)
    print(max(dp[len(first)][len(second)]))


if __name__ == "__main__":
    main()
