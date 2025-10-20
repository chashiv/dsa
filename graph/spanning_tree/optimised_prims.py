# https://leetcode.com/problems/min-cost-to-connect-all-points/description/
from typing import List


class Solution:
    INFINITY = float("inf")

    def setup(self, points):
        self.n = len(points)
        self.visited = [False] * self.n
        self.distance = [self.INFINITY] * self.n

    def get_distance(self, p1, p2):
        return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        self.setup(points)
        self.distance[0] = 0

        minimum_spanning_cost = 0
        for _ in range(self.n):
            vertex = -1
            for j in range(self.n):
                if self.visited[j]:
                    continue
                if vertex == -1 or self.distance[vertex] > self.distance[j]:
                    vertex = j

            self.visited[vertex] = True
            minimum_spanning_cost += self.distance[vertex]

            for new_vertex in range(self.n):
                if self.visited[new_vertex]:
                    continue
                distance = self.get_distance(points[vertex], points[new_vertex])
                if self.distance[new_vertex] > distance:
                    self.distance[new_vertex] = distance
        return minimum_spanning_cost
