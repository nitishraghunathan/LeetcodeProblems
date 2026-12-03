class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left, right = 0, len(nums)-1
        counter = 0
        while counter <= right:
            if nums[counter] == 0:
                nums[left], nums[counter] = nums[counter], nums[left]
                left+=1
                counter+=1
            elif nums[counter] == 2:
                nums[right], nums[counter] = nums[counter], nums[right]
                right-=1
            else:
                counter+=1
        
        