# https://leetcode.com/problems/detect-cycles-in-2d-grid/description/
from typing import List


class Solution:
    DUMMY_PARENT = (-1, -1)

    def setup(self, grid):
        self.m, self.n = len(grid), len(grid[0])
        self.grid = grid
        self.visited = set()
        self.dirs = [[-1, 0], [0, 1], [1, 0], [0, -1]]

    def dfs(self, cell, parent):
        self.visited.add(cell)
        for dir in self.dirs:
            dx, dy = cell[0] + dir[0], cell[1] + dir[1]
            if (
                0 <= dx < self.m
                and 0 <= dy < self.n
                and self.grid[cell[0]][cell[1]] == self.grid[dx][dy]
            ):
                if (dx, dy) not in self.visited:
                    if self.dfs((dx, dy), cell):
                        return True
                elif (dx, dy) != parent:
                    return True
        return False

    def containsCycle(self, grid: List[List[str]]) -> bool:
        self.setup(grid)
        for i in range(self.m):
            for j in range(self.n):
                if (i, j) not in self.visited:
                    if self.dfs((i, j), self.DUMMY_PARENT):
                        return True

        return False
