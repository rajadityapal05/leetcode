
class Solution:
    def maxRepOpt1(self, text: str) -> int:
        ans = 0

        for ch in set(text):
            left = 0
            count = 0
            total = text.count(ch)

            for right in range(len(text)):
                if text[right] != ch:
                    count += 1

                while count > 1:
                    if text[left] != ch:
                        count -= 1
                    left += 1

                ans = max(ans, min(right - left + 1, total))

        return ans
