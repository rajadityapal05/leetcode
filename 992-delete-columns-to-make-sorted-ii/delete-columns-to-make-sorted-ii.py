from typing import List

class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        n = len(strs)
        m = len(strs[0])

        sorted_pairs = [False] * (n - 1)
        deletions = 0

        for col in range(m):
            delete = False

            for i in range(n - 1):
                if not sorted_pairs[i] and strs[i][col] > strs[i + 1][col]:
                    delete = True
                    break

            if delete:
                deletions += 1
                continue

            for i in range(n - 1):
                if strs[i][col] < strs[i + 1][col]:
                    sorted_pairs[i] = True

        return deletions