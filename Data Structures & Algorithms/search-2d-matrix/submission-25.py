import bisect
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        firsts = []
        # for i in range(m):
        #     if target == matrix[i][0]:
        #         return True
        #     firsts.append(matrix[i][0])
        row_ind = bisect.bisect_right(matrix, target, key=lambda x: x[0])-1
        print(row_ind)
        
        row = matrix[row_ind]
        
        proj = bisect.bisect_left(matrix[row_ind], target)
        print(proj)
        if proj >= n:
            return False
        return row[proj] == target