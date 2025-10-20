# https://leetcode.com/problems/minimum-height-trees/description/
from collections import defaultdict, deque
from typing import List


class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]

        graph = defaultdict(list)
        indegree = [0] * n
        for a, b in edges:
            indegree[b] += 1
            indegree[a] += 1
            graph[a].append(b)
            graph[b].append(a)

        queue = deque()
        for i in range(n):
            if indegree[i] == 1:
                queue.append(i)

        remaining = n

        while remaining > 2:
            count = len(queue)
            remaining -= count
            while count > 0:
                node = queue.popleft()
                for neighbour in graph[node]:
                    indegree[neighbour] -= 1
                    if indegree[neighbour] == 1:
                        queue.append(neighbour)
                count -= 1

        return list(queue)
