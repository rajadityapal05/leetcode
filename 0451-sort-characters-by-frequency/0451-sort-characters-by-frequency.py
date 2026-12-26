from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        freq = Counter(s)

        chars = sorted(freq, key=lambda ch: freq[ch], reverse=True)

        result = []

        for ch in chars:
            result.append(ch * freq[ch])

        return ''.join(result)