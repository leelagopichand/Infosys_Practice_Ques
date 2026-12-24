"""Count the reachable prefix while allowing a limited number of gaps.

Sample input (values are defined in the program): [1, 6, 12, 13], x = 5, k = 0
Sample output: 2
Time: O(n); space: O(1)
"""


def main():
    size = 4
    threshold = 5
    skips = 0
    values = [1, 6, 12, 13]
    maximum_reached = 0
    index = 0

    while index < size:
        if values[index] + threshold >= values[index + 1]:
            index += 1
            maximum_reached = index + 1
        elif skips > 0:
            index += 1
            skips -= 1
        else:
            break
    print(maximum_reached)


if __name__ == "__main__":
    main()
