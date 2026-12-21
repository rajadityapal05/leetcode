from typing import List
from collections import defaultdict
from bisect import bisect_left

class Solution:
    def numMatchingSubseq(self, s: str, words: List[str]) -> int:
        positions = defaultdict(list)

        for i, ch in enumerate(s):
            positions[ch].append(i)

        ans = 0

        for word in words:
            prev = -1
            found = True

            for ch in word:
                arr = positions[ch]
                idx = bisect_left(arr, prev + 1)

                if idx == len(arr):
                    found = False
                    break

                prev = arr[idx]

            if found:
                ans += 1

        return ans