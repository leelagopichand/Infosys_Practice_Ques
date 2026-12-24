"""Read scores and find the fewest students who must think fully.

Sample input:
3 5 2
4 3 2
Sample output: 1
Time: O(n log n); space: O(n)
"""

import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    size, target, divisor = data[:3]
    scores = data[3:3 + size]
    total = sum(scores)
    scores.sort(reverse=True)

    if total / divisor >= target:
        print(0)
        return

    current_sum = 0
    for index, score in enumerate(scores):
        current_sum += score
        expected = current_sum + (total - current_sum) / divisor
        if expected >= target:
            print(index + 1)
            return
    print(size)


if __name__ == "__main__":
    main()
