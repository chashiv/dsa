# https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/description/
from collections import deque
from typing import List


class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:
        row, col = len(grid), len(grid[0])

        if k >= row + col - 2:
            return row + col - 2

        visited = set()
        queue = deque([(k, 0, 0, 0)])
        visited.add((k, 0, 0))

        dirs = [[-1, 0], [0, 1], [1, 0], [0, -1]]

        steps = 0
        while queue:
            k, x, y, steps = queue.popleft()

            if k < 0:
                continue

            if x == row - 1 and y == col - 1:
                return steps

            for dir in dirs:
                x1, y1 = x + dir[0], y + dir[1]
                if x1 < 0 or x1 >= row or y1 < 0 or y1 >= col:
                    continue
                k1 = k - grid[x1][y1]
                if (k1, x1, y1) not in visited:
                    visited.add((k1, x1, y1))
                    queue.append((k1, x1, y1, steps + 1))
        return -1
