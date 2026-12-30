
class Solution:
    def strWithout3a3b(self, a: int, b: int) -> str:
        res = []

        while a > 0 or b > 0:
            if a > b:
                res.append("a")
                a -= 1

                if a > b and a > 0:
                    res.append("a")
                    a -= 1

                if b > 0:
                    res.append("b")
                    b -= 1

            else:
                res.append("b")
                b -= 1

                if b > a and b > 0:
                    res.append("b")
                    b -= 1

                if a > 0:
                    res.append("a")
                    a -= 1

        return "".join(res)
