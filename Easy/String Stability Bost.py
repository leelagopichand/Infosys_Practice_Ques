"""Maximize the number of distinct adjacent pairs after one adjacent swap.

Sample input (values are defined in the program): "abca"
Sample output: 3
Time: O(26^2*n); space: O(26^2)
"""


def main():
    text = "abca"
    size = len(text)
    frequencies = [[0] * 26 for _ in range(26)]
    distinct = 0

    for index in range(size - 1):
        first = ord(text[index]) - ord("a")
        second = ord(text[index + 1]) - ord("a")
        if frequencies[first][second] == 0:
            distinct += 1
        frequencies[first][second] += 1

    maximum = distinct
    for index in range(size - 1):
        temporary = [row[:] for row in frequencies]
        current = distinct

        # Remove the adjacent pairs affected by swapping text[index:index + 2].
        old_pairs = []
        if index > 0:
            old_pairs.append((text[index - 1], text[index]))
        old_pairs.append((text[index], text[index + 1]))
        if index + 2 < size:
            old_pairs.append((text[index + 1], text[index + 2]))
        for first_char, second_char in old_pairs:
            first = ord(first_char) - ord("a")
            second = ord(second_char) - ord("a")
            temporary[first][second] -= 1
            if temporary[first][second] == 0:
                current -= 1

        # Add the new pairs created by the swap.
        new_pairs = []
        if index > 0:
            new_pairs.append((text[index - 1], text[index + 1]))
        new_pairs.append((text[index + 1], text[index]))
        if index + 2 < size:
            new_pairs.append((text[index], text[index + 2]))
        for first_char, second_char in new_pairs:
            first = ord(first_char) - ord("a")
            second = ord(second_char) - ord("a")
            if temporary[first][second] == 0:
                current += 1
            temporary[first][second] += 1

        maximum = max(maximum, current)
    print(maximum)


if __name__ == "__main__":
    main()
