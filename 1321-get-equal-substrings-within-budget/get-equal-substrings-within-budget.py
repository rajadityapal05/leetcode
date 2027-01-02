
class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:

        left = 0
        total_cost = 0
        ans = 0

        for right in range(len(s)):

            # Calculate the cost of changing s[right] to t[right]
            total_cost += abs(ord(s[right]) - ord(t[right]))

            # Reduce the window if cost exceeds maxCost
            while total_cost > maxCost:
                total_cost -= abs(ord(s[left]) - ord(t[left]))
                left += 1

            # Update maximum window length
            ans = max(ans, right - left + 1)

        return ans
