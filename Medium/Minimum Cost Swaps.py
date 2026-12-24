"""Swap adjacent inverted values and report the total swap cost.

Sample input (values are defined in the program): [5, 2, 7, 5, 3]
Sample output: -1
Time: O(n); space: O(n)
"""


def main():
    values = [5, 2, 7, 5, 3]
    if len(set(values)) != len(values):
        print(-1)
        return

    cost = 0
    for index in range(len(values) - 1):
        if values[index + 1] < values[index]:
            cost += abs(values[index + 1] - values[index])
            values[index], values[index + 1] = values[index + 1], values[index]
    print(cost)


if __name__ == "__main__":
    main()
