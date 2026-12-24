"""Increase digits as needed so they never decrease from left to right.

Sample input (values are defined in the program): [9, 0, 1, 2]
Sample output: 24
Time: O(n); space: O(1)
"""


def main():
    digits = [9, 0, 1, 2]
    rotations = 0
    for index in range(1, len(digits)):
        if digits[index - 1] > digits[index]:
            rotations += (digits[index - 1] - digits[index] + 10) % 10
            digits[index] = digits[index - 1]
    print(rotations)


if __name__ == "__main__":
    main()
