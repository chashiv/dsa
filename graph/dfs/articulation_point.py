# https://www.geeksforgeeks.org/problems/articulation-point-1/1
"""
Do DFS traversal of the given graph. In DFS traversal, maintain a parent[] array where parent[u] stores the parent of vertex u.
To check if u is the root of the DFS tree and it has at least two children. For every vertex, count children. If the currently visited vertex u is root (parent[u] is NULL) and has more than two children, print it. 
To handle a second case where u is not the root of the DFS tree and it has a child v such that no vertex in the subtree rooted with v has a back edge to one of the ancestors in DFS tree of u maintain an array disc[] to store the discovery time of vertices.
For every node u, find out the earliest visited vertex (the vertex with minimum discovery time) that can be reached from the subtree rooted with u. So we maintain an additional array low[] such that low[u] = min(disc[u], disc[w]) , Here w is an ancestor of u and there is a back edge from some descendant of u to w.

"""


class Solution:
    def setup(self, V, adj):
        self.V = V
        self.time = 0
        self.graph = adj
        self.low = [-1] * self.V
        self.disc = [-1] * self.V
        self.parent = [None] * self.V
        self.visited = [False] * self.V
        self.articulation_points = [False] * self.V

    def dfs(self, node):
        self.visited[node] = True
        self.disc[node] = self.time
        self.low[node] = self.time
        self.time += 1

        children = 0
        for neighbour in self.graph[node]:
            if not self.visited[neighbour]:
                self.parent[neighbour] = node
                children += 1
                self.dfs(neighbour)

                self.low[node] = min(self.low[node], self.low[neighbour])

                if self.parent[node] is None and children > 1:
                    self.articulation_points[node] = True

                elif (
                    self.parent[node] is not None
                    and self.low[neighbour] >= self.disc[node]
                ):
                    self.articulation_points[node] = True

            elif neighbour != self.parent[node]:
                self.low[node] = min(self.low[node], self.disc[neighbour])

    def articulationPoints(self, V, adj):
        self.setup(V, adj)
        for i in range(self.V):
            if not self.visited[i]:
                self.dfs(i)

        ap = []
        for i in range(self.V):
            if self.articulation_points[i]:
                ap.append(i)
        return ap if ap else [-1]
