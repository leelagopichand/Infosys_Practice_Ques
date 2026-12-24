"""Find the minimum cost of an increasing subsequence of the requested length.

Sample input (values are defined in the program): [18, 12, 13, 2, 19], k = 3
Sample output: 6
Time: O(n^2*k); space: O(n*k)
"""


def main():
    values = [18, 12, 13, 2, 19]
    required_length = 3
    size = len(values)
    infinity = 10**9
    dp = [[infinity] * (required_length + 1) for _ in range(size)]

    # A length-one subsequence ending at position i has the original position cost.
    for index in range(size):
        dp[index][1] = index * index

    for current in range(size):
        for previous in range(current):
            if values[previous] < values[current]:
                for length in range(2, required_length + 1):
                    if dp[previous][length - 1] != infinity:
                        position_cost = (current + 1 - length) ** 2
                        dp[current][length] = min(
                            dp[current][length],
                            dp[previous][length - 1] + position_cost,
                        )

    answer = min(dp[index][required_length] for index in range(size))
    print(-1 if answer == infinity else answer)


if __name__ == "__main__":
    main()
