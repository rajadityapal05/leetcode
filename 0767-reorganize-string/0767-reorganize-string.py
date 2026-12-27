from collections import Counter
import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:
        freq = Counter(s)

        if max(freq.values()) > (len(s) + 1) // 2:
            return ""

        heap = [(-count, char) for char, count in freq.items()]
        heapq.heapify(heap)

        result = []
        prev = None

        while heap:
            count, char = heapq.heappop(heap)

            result.append(char)

            if prev:
                heapq.heappush(heap, prev)

            count += 1

            if count < 0:
                prev = (count, char)
            else:
                prev = None

        return ''.join(result)