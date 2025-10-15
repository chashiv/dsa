# https://leetcode.com/problems/accounts-merge/description/
from collections import defaultdict
from typing import List


class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, i):
        if self.parent[i] == i:
            return i

        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        i_p = self.find(i)
        j_p = self.find(j)

        if i_p == j_p:
            return

        if self.rank[i_p] > self.rank[j_p]:
            self.parent[j_p] = i_p
            self.rank[i_p] += self.rank[j_p]
        else:
            self.parent[i_p] = self.parent[j_p]
            self.rank[j_p] += self.rank[i_p]


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        total_accounts = len(accounts)
        uf = UnionFind(total_accounts)

        email_index_map = {}
        for i in range(total_accounts):
            for email in accounts[i][1:]:
                if email in email_index_map:
                    uf.union(i, email_index_map[email])
                else:
                    email_index_map[email] = i

        index_email_map = defaultdict(set)
        for email, index in email_index_map.items():
            index_email_map[uf.find(index)].add(email)

        merged_accounts = []
        for index, emails in index_email_map.items():
            name = accounts[index][0]
            merged_accounts.append([name] + sorted(emails))

        return merged_accounts
