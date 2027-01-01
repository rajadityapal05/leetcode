
from collections import defaultdict

class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:

        count = defaultdict(int)
        freq = [0] * 26
        unique = 0
        ans = 0

        # First window
        for i in range(minSize):
            idx = ord(s[i]) - ord('a')

            if freq[idx] == 0:
                unique += 1

            freq[idx] += 1

        if unique <= maxLetters:
            count[s[:minSize]] += 1
            ans = 1

        # Slide the window
        for right in range(minSize, len(s)):
            # Remove the leftmost character
            left_idx = ord(s[right - minSize]) - ord('a')

            freq[left_idx] -= 1

            if freq[left_idx] == 0:
                unique -= 1

            # Add the new character
            right_idx = ord(s[right]) - ord('a')

            if freq[right_idx] == 0:
                unique += 1

            freq[right_idx] += 1

            # Check the current window
            if unique <= maxLetters:
                substring = s[right - minSize + 1:right + 1]

                count[substring] += 1
                ans = max(ans, count[substring])

        return ans
