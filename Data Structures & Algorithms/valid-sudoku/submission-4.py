class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        square_map = {}
        column_map = {}
        for i, row in enumerate(board):
            row_set = set()
            for j, element in enumerate(row):
                if element != ".":
                    
                    
                    if element in row_set:
                        return False
                    else:
                        row_set.add(element)
                    
                    if j in column_map:
                        col_set = column_map[j]
                        if element in col_set:
                            return False
                        else:
                            col_set.add(element)
                    else:
                            col_set = set()
                            col_set.add(element)
                            column_map[j] = col_set

                    square = (i//3, j//3)
                    if square in square_map:
                        square_set = square_map[square]
                        if element in square_set:
                            return False
                        else:
                            square_set.add(element)
                    else:
                            square_set = set()
                            square_set.add(element)
                            square_map[square] = square_set

                        
        return True

        