class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        red = 0 
        white = 0 
        blue = 0
        for i in range(n):
            if nums[i] == 0:
                red += 1 
            elif nums[i] == 1:
                white += 1 
            else:
                blue += 1 
        if blue > 0:
            nums[n-blue: n] = [2] * blue
        if white >0:
            nums[n- blue - white: n-blue] = [1] * white
        if red > 0:
            nums[0:n-blue-white] = [0] * red
