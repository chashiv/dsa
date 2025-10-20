# https://leetcode.com/problems/all-paths-from-source-lead-to-destination/description/
from collections import defaultdict
from typing import List


class Solution:
    WHITE = 1
    GRAY = 2
    BLACK = 3

    def setup(self, n, edges, source, destination):
        self.n = n

        self.graph = defaultdict(list)
        for a, b in edges:
            self.graph[a].append(b)

        self.source = source
        self.destination = destination

        self.states = [self.WHITE for _ in range(n)]

    def dfs(self, node):
        if node not in self.graph:
            return node == self.destination

        if self.states[node] != self.WHITE:
            return self.states[node] == self.BLACK

        self.states[node] = self.GRAY

        for neighbour in self.graph[node]:
            if not self.dfs(neighbour):
                return False

        self.states[node] = self.BLACK
        return True

    def leadsToDestination(
        self, n: int, edges: List[List[int]], source: int, destination: int
    ) -> bool:
        self.setup(n, edges, source, destination)
        return self.dfs(source)
