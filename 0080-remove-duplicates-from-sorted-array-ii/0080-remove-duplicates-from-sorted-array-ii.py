class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 1
        p1 = 0 
        p2 = 1
        while p2 < len(nums):
            count += 1
            if nums[p1] != nums[p2]:
                count = 1 
                p1 = p2

            if count > 2:
                nums.pop(p2)
                p2 -= 1
            p2 += 1 
            