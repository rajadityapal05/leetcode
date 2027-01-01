
class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        result = ""
        row = 0
        col = 0

        for ch in target:
            index = ord(ch) - ord('a')

            new_row = index // 5
            new_col = index % 5

            # Move up first
            while row > new_row:
                result += 'U'
                row -= 1

            # Move left first
            while col > new_col:
                result += 'L'
                col -= 1

            # Move down
            while row < new_row:
                result += 'D'
                row += 1

            # Move right
            while col < new_col:
                result += 'R'
                col += 1

            # Select the character
            result += '!'

        return result
