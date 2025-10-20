# https://leetcode.com/problems/word-ladder/description/
from collections import deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if beginWord == endWord or endWord not in wordList:
            return 0

        words_set = set(wordList)
        front_queue = deque([beginWord])
        back_queue = deque([endWord])

        front_visited = {beginWord: 1}
        back_visited = {endWord: 1}

        while front_queue and back_queue:
            if len(front_queue) > len(back_queue):
                front_queue, back_queue = back_queue, front_queue
                front_visited, back_visited = back_visited, front_visited

            for _ in range(len(front_queue)):
                word = front_queue.popleft()

                for index in range(len(word)):
                    for i in range(26):
                        character = chr(i + ord("a"))
                        updated_word = word[:index] + character + word[index + 1 :]

                        if updated_word in back_visited:
                            return front_visited[word] + back_visited[updated_word]

                        if (
                            updated_word in words_set
                            and updated_word not in front_visited
                        ):
                            words_set.remove(updated_word)
                            front_visited[updated_word] = front_visited[word] + 1
                            front_queue.append(updated_word)
        return 0
