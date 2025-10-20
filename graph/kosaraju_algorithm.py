# https://www.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1
from collections import defaultdict


class Solution:
    def setup(self, adj):
        self.n = len(adj)
        self.adj = adj
        self.visited = [False] * self.n
        self.topological_order = []

        self.rev_graph = defaultdict(list)
        for i in range(self.n):
            for j in self.adj[i]:
                self.rev_graph[j].append(i)

    def dfs(self, node):
        self.visited[node] = True
        for neighbour in self.adj[node]:
            if not self.visited[neighbour]:
                self.dfs(neighbour)
        self.topological_order.append(node)

    def dfs_rec(self, node):
        self.visited[node] = True
        for neighbour in self.rev_graph[node]:
            if not self.visited[neighbour]:
                self.dfs_rec(neighbour)

    def kosaraju(self, adj):
        self.setup(adj)
        for i in range(self.n):
            if not self.visited[i]:
                self.dfs(i)

        self.topological_order = self.topological_order[::-1]

        self.visited = [False] * self.n
        ans = 0
        for i in self.topological_order:
            if not self.visited[i]:
                self.dfs_rec(i)
                ans += 1
        return ans
