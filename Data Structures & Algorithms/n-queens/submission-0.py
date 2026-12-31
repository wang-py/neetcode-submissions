class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        queen = []
        cols, down_right, down_left = [], [], []

        def check_row(row):
            if row < n:
                for i in range(n):
                    one_q = ['.'] * n
                    if i in cols or i - row in down_right or i + row in down_left:
                        continue
                    one_q[i] = 'Q'
                    queen.append("".join(one_q))
                    cols.append(i)
                    down_right.append(i - row)
                    down_left.append(i + row)
                    check_row(row + 1)
                    cols.pop()
                    down_right.pop()
                    down_left.pop()
                    queen.pop()
            else:
                res.append(queen.copy())
            return 

        
        check_row(0)

        return res
