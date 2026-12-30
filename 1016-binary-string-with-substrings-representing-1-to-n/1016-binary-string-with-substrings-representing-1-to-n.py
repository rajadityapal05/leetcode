
class Solution:
    def queryString(self, s: str, n: int) -> bool:
        length = len(s)
        bits = n.bit_length()
        half = n // 2 + 1
        boundary = 1 << (bits - 1)

        count_long = max(0, n - boundary + 1)
        count_short = max(0, boundary - half)

        if count_long > length - bits + 1:
            return False

        if count_short > length - bits + 2:
            return False

        for i in range(n, half - 1, -1):
            if bin(i)[2:] not in s:
                return False

        return True
