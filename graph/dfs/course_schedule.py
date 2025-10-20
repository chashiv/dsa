# https://leetcode.com/problems/course-schedule/description/
from collections import defaultdict
from typing import List


class Solution:
    WHITE = 1
    GRAY = 2
    BLACK = 3

    def setup(self, numCourses, prerequisites):
        self.n = numCourses
        self.prerequisites = prerequisites

        self.graph = defaultdict(list)
        for a, b in prerequisites:
            self.graph[b].append(a)

        self.states = [self.WHITE] * self.n

    def dfs(self, node):
        if self.states[node] == self.GRAY:
            return True

        self.states[node] = self.GRAY

        for neighbour in self.graph[node]:
            if self.states[neighbour] != self.BLACK:
                if self.dfs(neighbour):
                    return True
        self.states[node] = self.BLACK
        return False

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        self.setup(numCourses, prerequisites)
        for i in range(self.n):
            if self.states[i] != self.BLACK:
                if self.dfs(i):
                    return False
        return True
