# https://leetcode.com/problems/network-delay-time/description/
from collections import defaultdict
import heapq
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        visited = [False] * n

        count = 0

        graph = defaultdict(list)
        for a, b, w in times:
            graph[a - 1].append([w, b - 1])

        # w, v
        pq = [(0, k - 1)]

        count = 0
        max_time = 0
        while count < n and pq:
            curr_weight, vertex = heapq.heappop(pq)

            if visited[vertex]:
                continue

            count += 1
            visited[vertex] = True
            max_time = max(curr_weight, max_time)

            for weight, neighbour in graph[vertex]:
                if visited[neighbour]:
                    continue

                heapq.heappush(pq, (curr_weight + weight, neighbour))
        return max_time if count == n else -1
