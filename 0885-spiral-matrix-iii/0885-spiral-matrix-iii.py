from typing import List

class Solution:
    def spiralMatrixIII(self, rows: int, cols: int, rStart: int, cStart: int) -> List[List[int]]:
        result = [[rStart, cStart]]

        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        r, c = rStart, cStart
        steps = 1
        direction = 0

        while len(result) < rows * cols:
            for _ in range(2):
                dr, dc = directions[direction]

                for _ in range(steps):
                    r += dr
                    c += dc

                    if 0 <= r < rows and 0 <= c < cols:
                        result.append([r, c])

                direction = (direction + 1) % 4

            steps += 1

        return result