# https://leetcode.com/problems/min-cost-to-connect-all-points/description/
from typing import List


class Solution:
    def setup(self, n):
        self.edges = []
        self.root = [i for i in range(n)]
        self.rank = [1 for _ in range(n)]

    def find(self, x):
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] > self.rank[root_y]:
            self.root[root_y] = root_x
            self.rank[root_x] += self.rank[root_y]
        else:
            self.root[root_x] = root_y
            self.rank[root_y] += self.rank[root_x]

        return True

    def get_distance(self, x, y):
        return abs(x[0] - y[0]) + abs(x[1] - y[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        self.setup(n)

        for i in range(n):
            for j in range(i + 1, n):
                distance = self.get_distance(points[i], points[j])
                self.edges.append([distance, i, j])

        self.edges.sort()

        count = 0
        minimum_spainning_weight = 0
        for edge in self.edges:
            weight, a, b = edge
            if self.union(a, b):
                minimum_spainning_weight += weight
                count += 1
                if count == n - 1:
                    break
        return minimum_spainning_weight
