
from typing import List

class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:

        def isStretchy(word):
            i = j = 0

            while i < len(s) and j < len(word):

                if s[i] != word[j]:
                    return False

                char = s[i]

                len_s = 0
                len_w = 0

                while i < len(s) and s[i] == char:
                    len_s += 1
                    i += 1

                while j < len(word) and word[j] == char:
                    len_w += 1
                    j += 1

                if len_s < len_w:
                    return False

                if len_s < 3 and len_s != len_w:
                    return False

            return i == len(s) and j == len(word)

        count = 0

        for word in words:
            if isStretchy(word):
                count += 1

        return count
