class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # check rows
        for row in board:
            seen = set()
            for c in row:
                if c.isalnum():
                    if c in seen:
                        return False
                    seen.add(c)

        # check columns
        for j in range(9):
            seen = set()
            for i in range(9):
                c = board[i][j]
                if c.isalnum():
                    if c in seen:
                        return False
                    seen.add(c)

        # check sub-boxes
        for i in range(3):
            for j in range(3):
                seen = set()
                for si in range(3):
                    for sj in range(3):
                        c = board[i * 3 + si][j * 3 + sj]
                        if c.isalnum():
                            if c in seen:
                                return False
                            seen.add(c)

        return True


s = Solution()
assert s.isValidSudoku(
    [["1","2",".",".","3",".",".",".","."],
     ["4",".",".","5",".",".",".",".","."],
     [".","9","8",".",".",".",".",".","3"],
     ["5",".",".",".","6",".",".",".","4"],
     [".",".",".","8",".","3",".",".","5"],
     ["7",".",".",".","2",".",".",".","6"],
     [".",".",".",".",".",".","2",".","."],
     [".",".",".","4","1","9",".",".","8"],
     [".",".",".",".","8",".",".","7","9"]]
)
assert not s.isValidSudoku(
    [["1","2",".",".","3",".",".",".","."],
     ["4",".",".","5",".",".",".",".","."],
     [".","9","1",".",".",".",".",".","3"],
     ["5",".",".",".","6",".",".",".","4"],
     [".",".",".","8",".","3",".",".","5"],
     ["7",".",".",".","2",".",".",".","6"],
     [".",".",".",".",".",".","2",".","."],
     [".",".",".","4","1","9",".",".","8"],
     [".",".",".",".","8",".",".","7","9"]]
)
