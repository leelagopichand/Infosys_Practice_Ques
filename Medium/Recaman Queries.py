"""Process point updates and range-maximum queries using a segment tree.

Sample input (values are defined in the program): [7373, 5968, 3638, 47, 6985, 8219, 59, 8319, 9100, 9750], then six range-query/update operations.
Sample output: 1233
Time: O((n + q) log n + q*steps); space: O(n + max_value)
"""


MAX_VALUE = 1_000_000
STEPS = 5_000
FORTUNATE = {
    3, 5, 7, 13, 23, 17, 19, 37, 61, 67, 71, 47, 107, 59, 109, 89, 103, 79
}
recaman_scores = {}


class SegmentTree:
    """A segment tree supporting point updates and range maximum queries."""

    def __init__(self, values):
        self.size = len(values)
        self.tree = [0] * (4 * self.size)
        self._build(0, 0, self.size - 1, values)

    def _build(self, node, left, right, values):
        if left == right:
            self.tree[node] = values[left]
            return
        middle = (left + right) // 2
        self._build(2 * node + 1, left, middle, values)
        self._build(2 * node + 2, middle + 1, right, values)
        self.tree[node] = max(self.tree[2 * node + 1], self.tree[2 * node + 2])

    def query(self, query_left, query_right):
        return self._query(0, 0, self.size - 1, query_left, query_right)

    def _query(self, node, left, right, query_left, query_right):
        if query_right < left or query_left > right:
            return -10**30
        if query_left <= left and right <= query_right:
            return self.tree[node]
        middle = (left + right) // 2
        return max(
            self._query(2 * node + 1, left, middle, query_left, query_right),
            self._query(2 * node + 2, middle + 1, right, query_left, query_right),
        )

    def update(self, index, value):
        self._update(0, 0, self.size - 1, index, value)

    def _update(self, node, left, right, index, value):
        if left == right:
            self.tree[node] = value
            return
        middle = (left + right) // 2
        if index <= middle:
            self._update(2 * node + 1, left, middle, index, value)
        else:
            self._update(2 * node + 2, middle + 1, right, index, value)
        self.tree[node] = max(self.tree[2 * node + 1], self.tree[2 * node + 2])


def recaman_score(start):
    if start in recaman_scores:
        return recaman_scores[start]

    visited = {start}
    current = start
    step = 0
    for amount in range(1, STEPS + 1):
        next_value = current - amount
        if next_value > 0 and next_value not in visited:
            following = next_value
        else:
            following = current + amount

        step += 1
        if following in visited or following > MAX_VALUE:
            break
        visited.add(following)
        current = following

    multiplier = 17 if start in FORTUNATE else 1
    score = step * multiplier
    recaman_scores[start] = score
    return score


def main():
    values = [7373, 5968, 3638, 47, 6985, 8219, 59, 8319, 9100, 9750]
    queries = [
        (0, 6, 8951),
        (1, 1, 7),
        (1, 2, 5),
        (1, 6, 8),
        (0, 4, 2190),
        (1, 2, 6),
    ]
    tree = SegmentTree(values)
    total_score = 0

    for query_type, first, second in queries:
        if query_type == 0:
            tree.update(first, second)
        else:
            maximum = tree.query(first, second)
            total_score += recaman_score(maximum)
    print(total_score)


if __name__ == "__main__":
    main()
