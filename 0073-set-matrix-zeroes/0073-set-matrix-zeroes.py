class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n =len(matrix[0])
        
        zero_row = [False] * m
        zero_col =[False] * n
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zero_row[i] = True
                    zero_col[j] = True
        for i in range(m):
            for j in range(n):
                if zero_row[i] or zero_col[j]:
                    matrix[i][j] = 0 
        
  