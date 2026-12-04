class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = []
        def de_quy(attend,index):
            if attend not in result:
                result.append(attend[:])
                
            if index >= len(nums):
               return 
            attend.append(nums[index])
            de_quy(attend,index+1)
            attend.pop()
            de_quy(attend,index+1)
            
       
        de_quy([],0)
        return result
