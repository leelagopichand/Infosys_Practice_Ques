"""Select up to k non-overlapping intervals with maximum total weight.

Sample input (values are defined in the program): [[2, 5, 15], [9, 13, 6], [38, 38, 2], [6, 9, 33], [39, 39, 46], [42, 55, 15]], k = 4
Sample output: six DP states ending with [0, 46, 79, 94, 109], then 109.
Time: O(n log n + n*k); space: O(n+k)
"""


def last_compatible(intervals, current):
    """Return the last prior interval whose end is before this interval starts."""
    low = 0
    high = current - 1
    while low <= high:
        middle = low + (high - low) // 2
        if intervals[middle][1] < intervals[current][0]:
            if middle + 1 <= high and intervals[middle + 1][1] < intervals[current][0]:
                low = middle + 1
            else:
                return middle
        else:
            high = middle - 1
    return -1


def main():
    intervals = [
        [2, 5, 15],
        [9, 13, 6],
        [38, 38, 2],
        [6, 9, 33],
        [39, 39, 46],
        [42, 55, 15],
    ]
    required_count = 4
    intervals.sort(key=lambda interval: interval[1])
    previous = [
        last_compatible(intervals, index) for index in range(len(intervals))
    ]

    impossible = -(2**31)
    best = [impossible] * (required_count + 1)
    best[0] = 0
    for index, interval in enumerate(intervals):
        updated = best[:]
        for count in range(1, required_count + 1):
            if best[count - 1] != impossible:
                value = interval[2]
                if previous[index] != -1:
                    value += best[count - 1]
                updated[count] = max(updated[count], value)
        best = updated
        print(best)

    answer = best[required_count]
    print(-1 if answer < 0 else answer)


if __name__ == "__main__":
    main()
