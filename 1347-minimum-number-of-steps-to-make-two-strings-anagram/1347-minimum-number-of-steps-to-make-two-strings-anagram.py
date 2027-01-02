
class Solution:
    def minSteps(self, s: str, t: str) -> int:
        freq = [0] * 26

        # Count characters in s
        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        steps = 0

        # Check characters in t
        for ch in t:
            index = ord(ch) - ord('a')

            if freq[index] > 0:
                freq[index] -= 1
            else:
                steps += 1

        return steps
