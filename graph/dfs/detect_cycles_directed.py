from typing import List


class Graph:
    def __init__(self, vertices: int):
        self.V = vertices
        self.adj = [[] for _ in range(vertices)]
        self.visited = [False] * vertices
        self.recursion_stack = [False] * vertices

    def add_edge(self, u: int, v: int):
        self.adj[u].append(v)

    def dfs(self, source: int) -> bool:
        self.visited[source] = True
        self.recursion_stack[source] = True

        for neighbor in self.adj[source]:
            if not self.visited[neighbor]:
                if self.dfs(neighbor):
                    return True
            elif self.recursion_stack[neighbor]:
                return True

        self.recursion_stack[source] = False
        return False

    def dfs_util(self) -> bool:
        for i in range(self.V):
            if not self.visited[i]:
                if self.dfs(i):
                    return True
        return False


if __name__ == "__main__":
    g = Graph(6)
    g.add_edge(0, 1)
    g.add_edge(1, 2)
    # Uncomment to introduce a cycle:
    # g.add_edge(2, 0)
    # g.add_edge(3, 4)
    # g.add_edge(4, 5)
    # g.add_edge(5, 3)

    if g.dfs_util():
        print("Contains cycle")
    else:
        print("Does not contain cycle")
