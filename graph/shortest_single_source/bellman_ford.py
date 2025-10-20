# https://leetcode.com/problems/cheapest-flights-within-k-stops/description/

from collections import defaultdict
from typing import List


class Solution:
    INFINITY = float("inf")

    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:

        graph = [[] for _ in range(n)]
        for start, end, cost in flights:
            graph[start].append((end, cost))

        prev_distance = [self.INFINITY] * n
        prev_distance[src] = 0

        for _ in range(k + 1):
            curr_distance = prev_distance[:]
            for current_node in range(n):
                for neighbor, cost in graph[current_node]:
                    if prev_distance[current_node] == self.INFINITY:
                        continue
                    if curr_distance[neighbor] > prev_distance[current_node] + cost:
                        curr_distance[neighbor] = prev_distance[current_node] + cost
            prev_distance = curr_distance

        return prev_distance[dst] if prev_distance[dst] != self.INFINITY else -1
