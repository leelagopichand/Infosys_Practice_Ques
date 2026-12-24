"""Adjust adjacent temperatures until every difference is at most one.

Sample input (values are defined in the program): [4, 9, 3, 2, 7]
Sample output: adjustment trace; final values [4, 4, 3, 2, 3] and total points 9.
Time: O(n); space: O(n)
"""


def main():
    values = [4, 9, 3, 2, 7]
    points = 0

    for index in range(len(values) - 1, 0, -1):
        difference = abs(values[index] - values[index - 1])
        if difference > 1:
            points += difference - 1
            if values[index] > values[index - 1]:
                values[index] = values[index - 1] + 1
            else:
                values[index - 1] = values[index] + 1
            print(index, points)
            print("entered")

    for index in range(len(values) - 1):
        difference = abs(values[index] - values[index + 1])
        if difference > 1:
            points += difference - 1
            if values[index] > values[index + 1]:
                values[index] = values[index + 1] + 1
            else:
                values[index + 1] = values[index] + 1
            print(index, points)

    print(values)
    print(points)


if __name__ == "__main__":
    main()
