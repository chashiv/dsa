# https://leetcode.com/problems/optimize-water-distribution-in-a-village/description/
from typing import List


class UnionFind:
    def __init__(self, n):
        self.n = n
        self.rank = [0] * n
        self.parent = [i for i in range(n)]

    def find(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        i_p = self.find(i)
        j_p = self.find(j)

        if i_p == j_p:
            return False

        if self.rank[i_p] > self.rank[j_p]:
            self.parent[j_p] = i_p
            self.rank[i_p] += self.rank[j_p]
        else:
            self.parent[i_p] = j_p
            self.rank[j_p] += self.rank[i_p]
        return True


class Solution:
    def minCostToSupplyWater(
        self, n: int, wells: List[int], pipes: List[List[int]]
    ) -> int:
        if not n or not wells or not pipes:
            return -1

        connections = []
        # connecting cost for ground water to houses
        for index, weight in enumerate(wells):
            connections.append((weight, 0, index + 1))

        # connectin cost for pipes
        for h1, h2, weight in pipes:
            connections.append((weight, h1, h2))

        # we will make sure all house are connected via pipes and atleast one well
        connections.sort(key=lambda x: x[0])
        uf = UnionFind(n + 1)

        total_cost = 0
        for weight, h1, h2 in connections:
            if uf.union(h1, h2):
                total_cost += weight

        return total_cost
