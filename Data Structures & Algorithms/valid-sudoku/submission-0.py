class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows
        for row in board:
            r = {}
            for num in row:
                if num.isdigit():
                    r[num] = r.get(num, 0) + 1
                    if r[num] > 1:
                        return False
        
        # columns
        for i in range(len(board)):
            c = {}
            for row in board:
                if row[i].isdigit():
                    c[row[i]] = c.get(row[i], 0) + 1
                    if c[row[i]] > 1:
                        return False
        
        # boxes
        k = 0
        l = 0
        while k < 9:
            while l < 9:
                b = {}
                for i in range(k, k + 3):
                    for j in range(l, l + 3):
                        if board[i][j].isdigit():
                            b[board[i][j]] = b.get(board[i][j], 0) + 1
                            if b[board[i][j]] > 1:
                                return False
                l += 3
            l = 0
            k += 3

        return True