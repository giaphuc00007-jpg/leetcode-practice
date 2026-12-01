class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        m = len(matrix)
        n = len(matrix[0])
        left = 0
        right =m-1
        while left<=right:
            if left >right:
                return right
            
            mid = (left+right) // 2 
            if matrix[mid][0] == target:
                return True 
            elif matrix[mid][0] < target:
                left = mid+1
            else:
                right = mid-1
        row = right
        if row < 0:
            return False
        left = 0 
        right = n-1 
        while left<=right:
            if left >right:
                return right
            
            mid = (left+right) // 2 
            if matrix[row][mid] == target:
                return True 
            elif matrix[row][mid] < target:
                left = mid+1
            else:
                right = mid-1
        return False
 
            
            
        