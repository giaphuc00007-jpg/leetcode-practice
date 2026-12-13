class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: bool
        """
        nums.sort()
        if len(nums) == 1 and nums[0] != target:
            return  False
        def dequy(left,right):
            if left >= right:
                return left
            mid = (left+right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return dequy(mid+1,right)
            else:
                return dequy(left,mid-1)
        vi_tri = dequy(0,len(nums)-1)
        if nums[vi_tri] == target:
            return True 
        else:
            return False
            