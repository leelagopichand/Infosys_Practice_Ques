"""Find the maximum sum when selecting a value skips the following positions.

Sample input (values are defined in the program): [1, 1, 1, 1, 1]
Sample output: 3
Time: O(n); space: O(n)
"""


def main():
    values = [1, 1, 1, 1, 1]
    size = len(values)
    best_from = [0] * size
    best_from[-1] = values[-1]

    for index in range(size - 2, -1, -1):
        next_index = index + values[index] + 1
        next_sum = best_from[next_index] if next_index < size else 0
        best_from[index] = max(values[index] + next_sum, best_from[index + 1])
    print(best_from[0])


if __name__ == "__main__":
    main()
