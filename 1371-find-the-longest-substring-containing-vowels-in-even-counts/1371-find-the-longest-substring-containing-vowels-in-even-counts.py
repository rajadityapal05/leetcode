
class Solution:
    def findTheLongestSubstring(self, s: str) -> int:

        # Store the first occurrence of each bitmask
        first = {0: -1}

        mask = 0
        ans = 0

        # Assign one bit to each vowel
        vowels = {
            'a': 0,
            'e': 1,
            'i': 2,
            'o': 3,
            'u': 4
        }

        for i, ch in enumerate(s):

            # Flip the bit when a vowel appears
            if ch in vowels:
                mask ^= (1 << vowels[ch])

            # Check whether this bitmask appeared before
            if mask in first:
                ans = max(ans, i - first[mask])
            else:
                first[mask] = i

        return ans
