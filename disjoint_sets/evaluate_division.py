# https://leetcode.com/problems/evaluate-division/description/

from collections import defaultdict
from typing import List


class UnionFind:
    def __init__(self):
        self.group = {}

    def union(self, i, j, value):
        numerator_id, numerator_weight = self.find(i)
        denominator_id, denominator_weight = self.find(j)

        if numerator_id != denominator_id:
            self.group[numerator_id] = (
                denominator_id,
                denominator_weight * value / numerator_weight,
            )

    def find(self, node_id):
        if node_id not in self.group:
            self.group[node_id] = (node_id, 1)

        group_id, node_weight = self.group[node_id]
        if node_id != group_id:
            new_group_id, group_weight = self.find(group_id)
            self.group[node_id] = (new_group_id, node_weight * group_weight)

        return self.group[node_id]


class Solution:
    def calcEquation(
        self, equations: List[List[str]], values: List[float], queries: List[List[str]]
    ) -> List[float]:
        uf = UnionFind()

        for [a, b], value in zip(equations, values):
            uf.union(a, b, value)

        solutions = []
        for numerator, denominator in queries:
            if numerator not in uf.group or denominator not in uf.group:
                solutions.append(-1)

            else:
                numerator_gid, numerator_weight = uf.find(numerator)
                denominator_gid, denominator_weight = uf.find(denominator)

                if numerator_gid != denominator_gid:
                    solutions.append(-1)
                else:
                    solutions.append(numerator_weight / denominator_weight)

        return solutions
