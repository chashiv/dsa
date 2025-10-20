# https://leetcode.com/problems/open-the-lock/
from collections import deque
from typing import List


class Solution:
    def __init__(self):
        self.visted = set()
        self.pending_combinations = deque()

    def openLock(self, deadends: List[str], target: str) -> int:
        self.visted = set(deadends)

        if "0000" in self.visted:
            return -1

        self.visted.add("0000")
        self.pending_combinations.append("0000")
        self.pending_combinations.append("#")

        turns = 0

        while self.pending_combinations:
            current_combination = self.pending_combinations.popleft()

            # check for levels
            if current_combination == "#":
                if len(self.pending_combinations) > 0:
                    self.pending_combinations.append("#")
                    turns += 1
            else:
                if current_combination == target:
                    return turns

                for i in range(4):
                    backup = int(current_combination[i])

                    for move in (-1, 1):
                        new_combination = (
                            current_combination[:i]
                            + str((backup + move) % 10)
                            + current_combination[i + 1 :]
                        )

                        if new_combination not in self.visted:
                            self.visted.add(new_combination)
                            self.pending_combinations.append(new_combination)
        return -1
