"""Match the strongest customers with tools, using limited amplification.

Sample input (values are defined in the program): needs = [2, 3, 4], tools = [1, 2, 3], k = 2
Sample output: 3
Time: O((n+m) log m); space: O(m)
"""

from bisect import bisect_left


def main():
    boosts = 2
    needs = [2, 3, 4]
    tools = sorted([1, 2, 3])
    rented = 0

    for need in sorted(needs, reverse=True):
        position = bisect_left(tools, need)
        if position < len(tools):
            tools.pop(position)
            rented += 1
            continue

        if boosts > 0:
            position = bisect_left(tools, (need + 1) // 2)
            if position < len(tools):
                tools.pop(position)
                rented += 1
                boosts -= 1
    print(rented)


if __name__ == "__main__":
    main()
