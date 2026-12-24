"""Maximize the path score where each cell is multiplied by the path minimum.

Sample input (values are defined in the program): grid = [[2, 3], [1, 4]]
Sample output: 18
Time: O(n*m*u log(n*m*u)) optimized; space: O(n*m*u), where u is the number of distinct minima.
"""

import heapq
from functools import lru_cache


def solve_recursive(grid, row, column, minimum_so_far):
    """Recursive version from the original source, memoized by position and minimum."""
    rows = len(grid)
    columns = len(grid[0])
    if row >= rows or column >= columns:
        return -10**30

    minimum_so_far = min(minimum_so_far, grid[row][column])

    @lru_cache(maxsize=None)
    def continue_from(r, c, current_minimum):
        if r >= rows or c >= columns:
            return -10**30
        current_minimum = min(current_minimum, grid[r][c])
        cell_score = current_minimum * grid[r][c]
        if r == rows - 1 and c == columns - 1:
            return cell_score
        return cell_score + max(
            continue_from(r + 1, c, current_minimum),
            continue_from(r, c + 1, current_minimum),
        )

    return continue_from(row, column, minimum_so_far)


def solve_optimized(grid):
    """Process the most promising path score first, keeping the best score per state."""
    rows = len(grid)
    columns = len(grid[0])
    initial_value = grid[0][0]
    initial_score = initial_value * initial_value
    queue = [(-initial_score, 0, 0, initial_value)]
    best = [[{} for _ in range(columns)] for _ in range(rows)]

    while queue:
        negative_score, row, column, minimum_so_far = heapq.heappop(queue)
        score = -negative_score
        if best[row][column].get(minimum_so_far, -1) >= score:
            continue
        best[row][column][minimum_so_far] = score

        if row == rows - 1 and column == columns - 1:
            return score

        for next_row, next_column in ((row + 1, column), (row, column + 1)):
            if next_row < rows and next_column < columns:
                next_minimum = min(minimum_so_far, grid[next_row][next_column])
                next_score = score + next_minimum * grid[next_row][next_column]
                heapq.heappush(
                    queue, (-next_score, next_row, next_column, next_minimum)
                )
    return 0


def main():
    grid = [[2, 3], [1, 4]]
    print(solve_optimized(grid))


if __name__ == "__main__":
    main()
