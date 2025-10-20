# https://leetcode.com/problems/min-cost-to-connect-all-points/description/
import heapq
from typing import List


class Solution:
    def get_distance(self, p1, p2):
        return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)

        pq = [(0, 0)]
        states = [False] * n
        minimum_spanning_weight = 0
        count = 0

        while count < n:
            weight, vertex = heapq.heappop(pq)

            if states[vertex]:
                continue

            states[vertex] = True
            minimum_spanning_weight += weight
            count += 1

            for i in range(n):
                if not states[i]:
                    new_weight = self.get_distance(points[vertex], points[i])
                    heapq.heappush(pq, (new_weight, i))

        return minimum_spanning_weight
