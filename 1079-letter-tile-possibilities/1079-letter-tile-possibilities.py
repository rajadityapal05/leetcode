
class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        freq = [0] * 26

        for ch in tiles:
            freq[ord(ch) - ord('A')] += 1

        def backtrack():
            count = 0

            for i in range(26):
                if freq[i] > 0:
                    count += 1
                    freq[i] -= 1

                    count += backtrack()

                    freq[i] += 1

            return count

        return backtrack()
