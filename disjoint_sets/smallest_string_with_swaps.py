from collections import defaultdict
from typing import List


class Solution:
    def setup(self, n):
        self.n = n
        self.root = [i for i in range(self.n)]
        self.rank = [1 for _ in range(self.n)]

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
            self.rank[root_x] += self.rank[root_y]
        else:
            self.root[root_x] = root_y
            self.rank[root_y] += self.rank[root_x]

    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        self.setup(len(s))

        for a, b in pairs:
            self.union(a, b)

        hash = defaultdict(list)

        for i in range(self.n):
            hash[self.find(i)].append(i)

        smallest_string = [""] * len(s)

        for children in hash.values():
            characters = []

            for child in children:
                characters.append(s[child])

            characters.sort()

            for index, child in enumerate(children):
                smallest_string[child] = characters[index]

        return "".join(smallest_string)


# DFS Based approach

# from collections import defaultdict
# from typing import List


# class Solution:
#     def setup(self, s, pairs):
#         self.s = s
#         self.n = len(s)
#         self.seen = set()
#         self.graph = defaultdict(list)
#         for a, b in pairs:
#             self.graph[a].append(b)
#             self.graph[b].append(a)

#     def dfs(self, node, characters, indices):
#         if node in self.seen:
#             return

#         self.seen.add(node)
#         characters.append(self.s[node])
#         indices.append(node)

#         for neighbour in self.graph[node]:
#             if neighbour not in self.seen:
#                 self.dfs(neighbour, characters, indices)

#     def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
#         self.setup(s, pairs)

#         smallest_string = [" "] * self.n
#         for i in range(self.n):
#             characters, indices = [], []
#             self.dfs(i, characters, indices)

#             characters.sort()
#             indices.sort()
#             for idx, index in enumerate(indices):
#                 smallest_string[index] = characters[idx]

#         return "".join(smallest_string)
