
import heapq
from typing import List

class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        n = len(arr)
        heap = []

        # Add the smallest fraction for each denominator
        for j in range(1, n):
            heapq.heappush(heap, (arr[0] / arr[j], 0, j))

        # Remove the smallest fraction k-1 times
        for _ in range(k - 1):
            value, i, j = heapq.heappop(heap)

            # Add the next fraction with the same denominator
            if i + 1 < j:
                heapq.heappush(heap, (arr[i + 1] / arr[j], i + 1, j))

        # The heap top is the kth smallest fraction
        value, i, j = heapq.heappop(heap)

        return [arr[i], arr[j]]
