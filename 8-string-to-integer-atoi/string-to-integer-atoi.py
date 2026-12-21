class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)
        sign = 1
        num = 0

        INT_MAX = 2147483647
        INT_MIN = -2147483648

        # Skip leading spaces
        while i < n and s[i] == ' ':
            i += 1

        # Check sign
        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1

        # Read digits
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            num = num * 10 + digit

            # Check overflow
            if sign * num > INT_MAX:
                return INT_MAX

            if sign * num < INT_MIN:
                return INT_MIN

            i += 1

        return sign * num