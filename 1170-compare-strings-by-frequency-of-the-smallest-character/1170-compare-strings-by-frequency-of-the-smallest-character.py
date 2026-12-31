
from bisect import bisect_right

class Solution:
    def numSmallerByFrequency(self, queries, words):
        def f(s):
            smallest = min(s)
            return s.count(smallest)

        freq = sorted(f(word) for word in words)

        ans = []

        for query in queries:
            count = f(query)
            idx = bisect_right(freq, count)
            ans.append(len(freq) - idx)

        return ans
