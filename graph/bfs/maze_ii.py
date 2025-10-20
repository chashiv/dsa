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

    def shortestDistance(
        self, maze: List[List[int]], start: List[int], destination: List[int]
    ) -> int:
        if not maze or not start or not destination:
            return -1

        if maze[start[0]][start[1]] == 1 or maze[destination[0]][destination[1]] == 1:
            return -1

        self.setup(maze, start, destination)

        queue = deque()

        distance = [[math.inf] * self.n for _ in range(self.m)]

        queue.append((start[0], start[1]))
        distance[start[0]][start[1]] = 0

        while queue:
            i, j = queue.popleft()
            for dir in self.dirs:
                x, y = i + dir[0], j + dir[1]

                # roll across
                count = 0
                while (
                    x >= 0 and x < self.m and y >= 0 and y < self.n and maze[x][y] == 0
                ):
                    x += dir[0]
                    y += dir[1]
                    count += 1

                # moving back one step as we reached wall
                x -= dir[0]
                y -= dir[1]

                if distance[i][j] + count < distance[x][y]:
                    distance[x][y] = distance[i][j] + count
                    queue.append((x, y))

        min_distance = distance[destination[0]][destination[1]]
        if min_distance == math.inf:
            return -1
        return min_distance
