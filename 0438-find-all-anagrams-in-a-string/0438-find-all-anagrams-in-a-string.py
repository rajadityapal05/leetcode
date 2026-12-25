
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []

        p_count = [0] * 26
        s_count = [0] * 26

        for char in p:
            p_count[ord(char) - ord('a')] += 1

        result = []
        window_size = len(p)

        for i in range(len(s)):
            # Add the current character
            s_count[ord(s[i]) - ord('a')] += 1

            # Remove the character outside the window
            if i >= window_size:
                s_count[ord(s[i - window_size]) - ord('a')] -= 1

            # Check if the current window is an anagram
            if s_count == p_count:
                result.append(i - window_size + 1)

        return result
