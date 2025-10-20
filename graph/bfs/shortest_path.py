# https://leetcode.com/problems/shortest-path-in-binary-matrix/description/
from collections import deque
from typing import List


class Solution:
    def __init__(self):
        self.dirs = [
            [-1, 0],
            [0, 1],
            [1, 0],
            [0, -1],
            [-1, -1],
            [1, 1],
            [-1, 1],
            [1, -1],
        ]

    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)

        if grid[0][0] != 0 or grid[n - 1][n - 1] != 0:
            return -1

        grid[0][0] = 1
        queue = deque([[0, 0]])

        while queue:
            x, y = queue.popleft()
            distance = grid[x][y]

            if x == n - 1 and y == n - 1:
                return distance

            for dir in self.dirs:
                x1, y1 = x + dir[0], y + dir[1]
                if 0 <= x1 < n and 0 <= y1 < n and grid[x1][y1] == 0:
                    grid[x1][y1] = distance + 1
                    queue.append([x1, y1])
        return -1
