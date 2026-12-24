"""Count extra thinking needed to reach the target score.

Sample input (values are defined in the program): scores = [10, 5, 8], target = 4, c = 2
Sample output: 0
Time: O(n log n); space: O(1)
"""


def main():
    scores = [10, 5, 8]
    target = 4
    divisor = 2
    total = 0

    # Java integer division is preserved before adding each choice score.
    for score in scores:
        total += score // divisor

    if total >= target:
        print(0)
        return

    scores.sort(reverse=True)
    for count, score in enumerate(scores, start=1):
        total += score - score // divisor
        if total >= target:
            print(count)
            return


if __name__ == "__main__":
    main()
