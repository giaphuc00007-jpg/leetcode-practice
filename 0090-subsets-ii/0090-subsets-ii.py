class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = []
        nums.sort()
        def backtracking(attend,index): 
            if attend not in result: 
                result.append(attend[:])
            if index >= len(nums): 
                return 
            attend.append(nums[index])
            backtracking(attend,index+1)
            attend.pop()
            backtracking(attend,index+1)
        backtracking([],0)
        return result
            
