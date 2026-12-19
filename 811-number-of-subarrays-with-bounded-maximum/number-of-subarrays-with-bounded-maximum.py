
from typing import List

class Solution:
    def numSubarrayBoundedMax(self, nums: List[int], left: int, right: int) -> int:

        def count(limit):
            result = 0
            current = 0

            for num in nums:
                if num <= limit:
                    current += 1
                else:
                    current = 0

                result += current

            return result

        return count(right) - count(left - 1)
