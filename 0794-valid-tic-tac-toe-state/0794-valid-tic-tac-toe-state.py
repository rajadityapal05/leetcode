
class Solution:
    def validTicTacToe(self, board: List[str]) -> bool:

        x_count = sum(row.count('X') for row in board)
        o_count = sum(row.count('O') for row in board)

        if x_count != o_count and x_count != o_count + 1:
            return False

        def wins(player):
            lines = []

            # Rows
            lines.extend(board)

            # Columns
            for i in range(3):
                lines.append(board[0][i] + board[1][i] + board[2][i])

            # Diagonals
            lines.append(board[0][0] + board[1][1] + board[2][2])
            lines.append(board[0][2] + board[1][1] + board[2][0])

            return any(line == player * 3 for line in lines)

        x_win = wins('X')
        o_win = wins('O')

        if x_win and o_win:
            return False

        if x_win and x_count != o_count + 1:
            return False

        if o_win and x_count != o_count:
            return False

        return True
