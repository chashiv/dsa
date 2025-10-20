# https://leetcode.com/problems/perfect-squares/description/
from collections import deque


class Solution:
    def numSquares(self, n: int) -> int:
        squares = [i * i for i in range(1, int(n**0.5) + 1)]
        queue = deque([n])
        count = 0
        while queue:
            count += 1
            sz = len(queue)
            while sz:
                remaining = queue.popleft()
                for sq in squares:
                    if remaining == sq:
                        return count
                    elif remaining < sq:
                        break
                    else:
                        queue.append(remaining - sq)
                sz -= 1
        return count
