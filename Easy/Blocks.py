"""Arrange blocks and print the resulting binary number.

Sample input (values are defined in the program): A = [2, 1, 2], B = [2, 2, 1]
Sample output: 868
Time: O(n log n + s); space: O(s), where s is the combined block-string length.
"""


def reverse(values):
    """Reverse a list in place."""
    for index in range(len(values) // 2):
        other = len(values) - index - 1
        values[index], values[other] = values[other], values[index]


def main():
    first = [2, 1, 2]
    second = [2, 2, 1]
    first.sort()
    reverse(first)
    second.sort()

    binary_text = ""
    for ones, zeros in zip(first, second):
        binary_text += "1" * ones
        binary_text += "0" * zeros
    print(int(binary_text, 2))


if __name__ == "__main__":
    main()
