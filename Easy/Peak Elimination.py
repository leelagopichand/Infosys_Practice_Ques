"""Remove local peaks until no interior peak remains.

Sample input (values are defined in the program): [1, 3, 4, 2, 4, 1]
Sample output:
[1, 3, 2, 4, 1]
[1, 2, 4, 1]
[1, 2, 1]
[1, 1]
4
Time: O(n^2); space: O(n)
"""


def main():
    values = [1, 3, 4, 2, 4, 1]
    removed = 0
    index = 1

    while index < len(values) - 1:
        if values[index] > values[index - 1] and values[index] > values[index + 1]:
            values.pop(index)
            index = index - 1 if index - 1 > 0 else index
            removed += 1
            print(values)
        else:
            index += 1
    print(removed)


if __name__ == "__main__":
    main()
