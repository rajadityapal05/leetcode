class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        result = []

        def backtrack(path, index):
            if index == len(s):
                result.append(path)
                return

            ch = s[index]

            if ch.isalpha():
                backtrack(path + ch.lower(), index + 1)
                backtrack(path + ch.upper(), index + 1)
            else:
                backtrack(path + ch, index + 1)

        backtrack("", 0)

        return result