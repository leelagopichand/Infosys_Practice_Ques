"""Find the maximum sum allowed by the adjacent remainder rule.

Sample input (values are defined in the program): [1, 3, 5, 7, 9, 11], k = 2
Sample output: 11
Time: O(n); space: O(n)
"""


def main():
    values = [1, 3, 5, 7, 9, 11]
    divisor = 2
    best = [0] * (len(values) + 1)
    best[1] = values[0]

    for length in range(2, len(values) + 1):
        current = values[length - 1]
        previous = values[length - 2]
        if current % divisor != previous % divisor:
            best[length] = best[length - 1] + current
        else:
            best[length] = max(best[length - 1], current)
    print(best[len(values)])


if __name__ == "__main__":
    main()
