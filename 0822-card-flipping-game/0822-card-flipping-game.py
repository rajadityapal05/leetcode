
from typing import List

class Solution:
    def flipgame(self, fronts: List[int], backs: List[int]) -> int:
        forbidden = set()

        for i in range(len(fronts)):
            if fronts[i] == backs[i]:
                forbidden.add(fronts[i])

        ans = float('inf')

        for num in fronts + backs:
            if num not in forbidden:
                ans = min(ans, num)

        return 0 if ans == float('inf') else ans
