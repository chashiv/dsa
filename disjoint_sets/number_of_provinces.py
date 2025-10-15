from typing import List


class Solution:
    def setup(self, isConnected):
        self.graph = isConnected
        self.n = len(isConnected)
        self.rank = [1 for _ in range(self.n)]
        self.root = [i for i in range(self.n)]

    def find(self, x):
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return

        if self.rank[root_x] > self.rank[root_y]:
            self.root[root_y] = root_x
        elif self.rank[root_y] > self.rank[root_x]:
            self.root[root_x] = root_y
        else:
            self.root[root_y] = root_x
            self.rank[root_x] += 1

    def is_connected(self, x, y):
        return self.find(x) == self.find(y)

    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        self.setup(isConnected)
        provinces = self.n

        for i in range(self.n):
            for j in range(i + 1, self.n):
                if self.graph[i][j] == 1 and not self.is_connected(i, j):
                    provinces -= 1
                    self.union(i, j)
        return provinces
