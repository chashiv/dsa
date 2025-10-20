# https://leetcode.com/problems/network-delay-time/description/
from collections import defaultdict
from typing import List


class Solution:
    INFINITY = float("inf")

    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        visited = [False] * n
        distance = [self.INFINITY] * n

        graph = defaultdict(list)
        for a, b, w in times:
            graph[a - 1].append([w, b - 1])

        distance[k - 1] = 0
        for _ in range(n):
            vertex = -1
            for i in range(n):
                if visited[i]:
                    continue
                if vertex == -1 or distance[vertex] > distance[i]:
                    vertex = i

            if visited[vertex]:
                continue

            visited[vertex] = True

            for weight, neighbour in graph[vertex]:
                if visited[neighbour]:
                    continue

                if distance[neighbour] > distance[vertex] + weight:
                    distance[neighbour] = distance[vertex] + weight

        max_time = max(distance)
        return -1 if max_time == self.INFINITY else max_time
