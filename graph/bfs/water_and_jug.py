# https://leetcode.com/problems/water-and-jug-problem/description/
from collections import deque


class Solution:
    def canMeasureWater(self, a: int, b: int, target: int) -> bool:
        if target > a + b:
            return False

        q = deque([0])
        seen = set()
        steps = [a, -a, b, -b]

        while q:
            cur = q.popleft()
            if cur == target:
                return True
            for step in steps:
                tot = cur + step
                if 0 <= tot <= a + b and tot not in seen:
                    seen.add(tot)
                    q.append(tot)
        return False
