"""Flip selected bits and multiply the longest one-transition subarray lengths.

Sample input (values are defined in the program): A = [0, 0, 0], flips = [1, 2]
Sample output: 9
Time: O(m*n); space: O(n)
"""


def find_subarray(values):
    start = 0
    end = 1
    maximum_length = 1
    transitions = 0
    while end < len(values):
        if values[end] != values[end - 1]:
            transitions += 1
        if transitions <= 1:
            maximum_length = max(maximum_length, end - start + 1)
        else:
            start = end
            transitions = 0
        end += 1
    return maximum_length


def main():
    values = [0, 0, 0]
    flips = [1, 2]
    product = 1
    for position in flips:
        values[position - 1] = 1 if values[position - 1] == 0 else 0
        product *= find_subarray(values)
    print(product)


if __name__ == "__main__":
    main()
