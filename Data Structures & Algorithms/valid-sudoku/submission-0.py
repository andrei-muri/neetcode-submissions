class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        lines = [{} for _ in range(9)]
        columns = [{} for _ in range(9)]
        boxes = [{} for _ in range(9)]
        for i in range(9):
            for j in range(9):
                n = board[i][j]
                box = self.get_box_number(i, j)
                if n.isdigit():
                    if n not in lines[i] and n not in columns[j] and n not in boxes[box]:
                        lines[i][n] = True
                        columns[j][n] = True
                        boxes[self.get_box_number(i, j)][n] = True 
                    else:
                        return False
        
        return True

    def get_box_number(self, i, j):
        if i < 3 and j < 3:
            return 0
        if i < 3 and j < 6:
            return 1
        if i < 3 and j < 9:
            return 2
        if i < 6 and j < 3:
            return 3
        if i < 6 and j < 6:
            return 4
        if i < 6 and j < 9:
            return 5
        if i < 9 and j < 3:
            return 6
        if i < 9 and j < 6:
            return 7
        if i < 9 and j < 9:
            return 8