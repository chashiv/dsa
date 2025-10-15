# https://leetcode.com/problems/number-of-islands/description/
from typing import List


class UnionFind:
    def __init__(self, grid):
        self.m, self.n = len(grid), len(grid[0])
        self.parent = [-1] * (self.m * self.n)
        self.rank = [1] * (self.m * self.n)
        self.count = 0

        for i in range(self.m):
            for j in range(self.n):
                if grid[i][j] == "1":
                    idx = i * self.n + j
                    self.parent[idx] = idx
                    self.count += 1

    def find(self, i):
        if self.parent[i] != i:
            self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        root_i, root_j = self.find(i), self.find(j)
        if root_i == root_j:
            return
        if self.rank[root_i] > self.rank[root_j]:
            self.parent[root_j] = root_i
            self.rank[root_i] += self.rank[root_j]
        else:
            self.parent[root_i] = root_j
            self.rank[root_j] += self.rank[root_i]
        self.count -= 1


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        uf = UnionFind(grid)
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        def get_index(i, j):
            return i * n + j

        def is_valid(i, j):
            return 0 <= i < m and 0 <= j < n

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    grid[i][j] = "0"
                    for di, dj in directions:
                        ni, nj = i + di, j + dj
                        if is_valid(ni, nj) and grid[ni][nj] == "1":
                            uf.union(get_index(i, j), get_index(ni, nj))

        return uf.count
