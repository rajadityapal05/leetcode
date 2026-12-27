class Solution:
    def ambiguousCoordinates(self, s: str) -> list[str]:

        def generate(num):
            result = []

            for i in range(1, len(num) + 1):
                left = num[:i]
                right = num[i:]

                if (len(left) == 1 or left[0] != '0') and (
                    not right or right[-1] != '0'
                ):
                    if right:
                        result.append(left + "." + right)
                    else:
                        result.append(left)

            return result

        digits = s[1:-1]
        result = []

        for i in range(1, len(digits)):
            left = digits[:i]
            right = digits[i:]

            left_nums = generate(left)
            right_nums = generate(right)

            for x in left_nums:
                for y in right_nums:
                    result.append("(" + x + ", " + y + ")")

        return result