# https://leetcode.com/problems/the-maze-ii/
from collections import deque
import math
from typing import List


class Solution:
    def setup(self, maze, start, destination):
        self.maze = maze
        self.start = start
        self.destination = destination
        self.m, self.n = len(maze), len(maze[0])
        self.dirs = [[-1, 0], [0, 1], [1, 0], [0, -1]]
        self.distance = [[math.inf] * self.n for _ in range(self.m)]

    def dfs(self, i, j):
        for dir in self.dirs:
            x, y = i + dir[0], j + dir[1]
            count = 0
            while (
                x >= 0 and x < self.m and y >= 0 and y < self.n and self.maze[x][y] == 0
            ):
                x += dir[0]
                y += dir[1]
                count += 1

                # moving one step back as we reached the wall
            x -= dir[0]
            y -= dir[1]

            if self.distance[i][j] + count < self.distance[x][y]:
                self.distance[x][y] = self.distance[i][j] + count
                self.dfs(x, y)

    def shortestDistance(
        self, maze: List[List[int]], start: List[int], destination: List[int]
    ) -> int:
        if not maze or not start or not destination:
            return -1

        if maze[start[0]][start[1]] == 1 or maze[destination[0]][destination[1]] == 1:
            return -1

        self.setup(maze, start, destination)

        self.distance[start[0]][start[1]] = 0
        self.dfs(start[0], start[1])

        min_distance = self.distance[destination[0]][destination[1]]
        if min_distance == math.inf:
            return -1
        return min_distance
