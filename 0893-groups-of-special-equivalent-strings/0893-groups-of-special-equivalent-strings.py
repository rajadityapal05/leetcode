class Solution:
    def numSpecialEquivGroups(self, words: List[str]) -> int:
        groups = set()

        for word in words:
            even = sorted(word[0::2])
            odd = sorted(word[1::2])

            signature = (tuple(even), tuple(odd))
            groups.add(signature)

        return len(groups)