
from typing import List

class Solution:
    def numFriendRequests(self, ages: List[int]) -> int:
        count = [0] * 121

        for age in ages:
            count[age] += 1

        ans = 0

        for ageA in range(1, 121):
            if count[ageA] == 0:
                continue

            for ageB in range(1, 121):
                if count[ageB] == 0:
                    continue

                if ageB <= 0.5 * ageA + 7:
                    continue

                if ageB > ageA:
                    continue

                ans += count[ageA] * count[ageB]

                if ageA == ageB:
                    ans -= count[ageA]

        return ans
