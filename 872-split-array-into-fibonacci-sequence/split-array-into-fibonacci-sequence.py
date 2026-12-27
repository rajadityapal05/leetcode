class Solution:
    def splitIntoFibonacci(self, num: str) -> list[int]:
        n = len(num)
        limit = 2**31 - 1

        for i in range(1, n):
            if num[0] == '0' and i > 1:
                break

            first = int(num[:i])

            for j in range(i + 1, n):
                if num[i] == '0' and j > i + 1:
                    break

                second = int(num[i:j])

                if first > limit or second > limit:
                    break

                # Reset both numbers for every new pair
                a = first
                b = second

                seq = [a, b]
                k = j

                while k < n:
                    c = a + b

                    if c > limit:
                        break

                    s = str(c)

                    if not num.startswith(s, k):
                        break

                    seq.append(c)
                    k += len(s)

                    a, b = b, c

                if k == n and len(seq) >= 3:
                    return seq

        return []