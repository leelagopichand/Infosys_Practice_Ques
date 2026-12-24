"""Remove tree leaves in increasing-value order and accumulate their costs.

Sample input (values are defined in the program): node values [5, 3, 4, 1, 2] and the listed edges.
Sample output: 28
Time: O(n log n); space: O(n)
"""

import heapq


def total_removal_cost(values, adjacency):
    size = len(values)
    degree = [0] + [len(adjacency[node]) for node in range(1, size + 1)]
    removed = [False] * (size + 1)
    queue = []

    # Add every node that starts as a leaf.
    for node in range(1, size + 1):
        if degree[node] <= 1:
            heapq.heappush(queue, (values[node - 1], node))

    cost = 0
    while queue:
        value, node = heapq.heappop(queue)
        if removed[node] or value != values[node - 1]:
            continue

        cost += value
        removed[node] = True
        for neighbor in adjacency[node]:
            if removed[neighbor]:
                continue
            values[neighbor - 1] += value
            degree[neighbor] -= 1
            if degree[neighbor] <= 1:
                heapq.heappush(queue, (values[neighbor - 1], neighbor))
    return cost


def main():
    values = [5, 3, 4, 1, 2]
    adjacency = [[] for _ in range(len(values) + 1)]
    edges = [(1, 2), (1, 3), (2, 4), (2, 5)]
    for first, second in edges:
        adjacency[first].append(second)
        adjacency[second].append(first)
    print(total_removal_cost(values, adjacency))


if __name__ == "__main__":
    main()
