# https://leetcode.com/problems/cheapest-flights-within-k-stops/description/
from collections import defaultdict, deque
from typing import List


class Solution:
    INFINITY = float("inf")

    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        graph = defaultdict(list)
        for a, b, cost in flights:
            graph[a].append((b, cost))

        queue = deque([(0, src, 0)])
        distance = [self.INFINITY] * n
        distance[src] = 0

        while queue:
            curr_cost, node, stops = queue.popleft()

            if stops > k:
                continue

            for neighbor, cost in graph[node]:
                new_cost = curr_cost + cost

                if new_cost < distance[neighbor]:
                    distance[neighbor] = new_cost
                    queue.append((new_cost, neighbor, stops + 1))

        return -1 if distance[dst] == self.INFINITY else distance[dst]
