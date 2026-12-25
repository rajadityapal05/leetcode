
class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0

        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        for char in freq:
            if freq[char] < k:
                parts = s.split(char)

                return max(
                    self.longestSubstring(part, k)
                    for part in parts
                )

        return len(s)
