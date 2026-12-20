
from typing import List

class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        dp = [[n] * n for _ in range(n)]

        for r, c in mines:
            dp[r][c] = 0

        ans = 0

        # Left to Right
        for r in range(n):
            count = 0
            for c in range(n):
                count = 0 if dp[r][c] == 0 else count + 1
                dp[r][c] = min(dp[r][c], count)

        # Right to Left
        for r in range(n):
            count = 0
            for c in range(n - 1, -1, -1):
                count = 0 if dp[r][c] == 0 else count + 1
                dp[r][c] = min(dp[r][c], count)

        # Top to Bottom
        for c in range(n):
            count = 0
            for r in range(n):
                count = 0 if dp[r][c] == 0 else count + 1
                dp[r][c] = min(dp[r][c], count)

        # Bottom to Top
        for c in range(n):
            count = 0
            for r in range(n - 1, -1, -1):
                count = 0 if dp[r][c] == 0 else count + 1
                dp[r][c] = min(dp[r][c], count)
                ans = max(ans, dp[r][c])

        return ans
