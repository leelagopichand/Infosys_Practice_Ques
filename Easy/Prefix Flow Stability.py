"""Track the prefix run while locally swapping descending neighbors.

Sample input (values are defined in the program): [5, 0, 13, 18, 0, 2]
Sample output: 4
Time: O(n); space: O(n)
"""


def main():
    values = [5, 0, 13, 18, 0, 2]
    length = len(values)
    prefix_lengths = [0] * length
    prefix_lengths[0] = 1
    maximum_length = 1

    for index in range(length - 1):
        if index - 1 >= 0 and values[index - 1] < values[index]:
            prefix_lengths[index] = prefix_lengths[index - 1] + 1

        if values[index] > values[index + 1]:
            values[index], values[index + 1] = values[index + 1], values[index]

        if index - 1 >= 0 and values[index - 1] < values[index]:
            prefix_lengths[index] = max(
                prefix_lengths[index], prefix_lengths[index - 1] + 1
            )
        elif index != 0:
            maximum_length = max(maximum_length, prefix_lengths[index])
            break
    print(maximum_length)


if __name__ == "__main__":
    main()
