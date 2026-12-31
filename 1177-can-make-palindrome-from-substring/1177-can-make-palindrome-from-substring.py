
class Solution:
    def canMakePaliQueries(self, s, queries):
        prefix = [0]
        mask = 0

        for ch in s:
            mask ^= 1 << (ord(ch) - ord('a'))
            prefix.append(mask)

        ans = []

        for left, right, k in queries:
            mask = prefix[right + 1] ^ prefix[left]
            odd = mask.bit_count()

            ans.append(odd // 2 <= k)

        return ans
