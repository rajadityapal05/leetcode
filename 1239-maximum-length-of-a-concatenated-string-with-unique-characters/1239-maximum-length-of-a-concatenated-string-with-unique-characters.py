
class Solution:
    def maxLength(self, arr: List[str]) -> int:

        masks = []

        for word in arr:
            mask = 0

            for ch in word:
                bit = 1 << (ord(ch) - ord('a'))

                if mask & bit:
                    break

                mask |= bit
            else:
                masks.append(mask)

        ans = 0

        def backtrack(index, mask):
            nonlocal ans

            ans = max(ans, mask.bit_count())

            for i in range(index, len(masks)):
                if mask & masks[i] == 0:
                    backtrack(i + 1, mask | masks[i])

        backtrack(0, 0)

        return ans
