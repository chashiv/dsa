from collections import deque
from typing import List


class Solution:
    FRESH = 1
    ROTTEN = 2

    def __init__(self):
        self.dirs = [[-1, 0], [0, 1], [1, 0], [0, -1]]

    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        fresh_oranges = 0
        queue = deque([])
        for i in range(m):
            for j in range(n):
                if grid[i][j] == self.ROTTEN:
                    queue.append([i, j])
                fresh_oranges += grid[i][j] == self.FRESH

        queue.append([-1, -1])
        time_elapsed = -1
        while queue:
            x, y = queue.popleft()
            if x == -1:
                time_elapsed += 1
                if queue:
                    queue.append([-1, -1])
            else:
                for dir in self.dirs:
                    x1, y1 = x + dir[0], y + dir[1]
                    if (
                        0 <= x1 < m
                        and 0 <= y1 < n
                        and fresh_oranges
                        and grid[x1][y1] == self.FRESH
                    ):
                        fresh_oranges -= 1
                        grid[x1][y1] = self.ROTTEN
                        queue.append([x1, y1])

        return -1 if fresh_oranges > 0 else time_elapsed
