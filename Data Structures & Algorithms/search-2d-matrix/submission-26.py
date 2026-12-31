import bisect
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        firsts = []
        row_ind = bisect.bisect_right(matrix, target, key=lambda x: x[0])-1
        row = matrix[row_ind]
        proj = bisect.bisect_left(matrix[row_ind], target)
        if proj >= n:
            return False
        return row[proj] == target