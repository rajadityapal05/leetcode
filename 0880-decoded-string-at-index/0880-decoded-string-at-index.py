class Solution:
    def decodeAtIndex(self, s: str, k: int) -> str:
        size = 0

        # First pass: calculate decoded string length
        for ch in s:
            if ch.isdigit():
                size *= int(ch)
            else:
                size += 1

        # Second pass: work backward
        for ch in reversed(s):
            k %= size

            if ch.isdigit():
                size //= int(ch)
            else:
                if k == 0:
                    return ch

                size -= 1