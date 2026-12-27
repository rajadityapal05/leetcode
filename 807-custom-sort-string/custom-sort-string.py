from collections import Counter

class Solution:
    def customSortString(self, order: str, s: str) -> str:
        freq = Counter(s)
        result = []

        for ch in order:
            result.append(ch * freq[ch])
            freq[ch] = 0

        for ch in freq:
            result.append(ch * freq[ch])

        return ''.join(result)