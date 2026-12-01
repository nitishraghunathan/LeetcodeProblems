class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []
        """
        1. I need to use spping of indexes in a postion
        How do i swap?
        result.append(list())
        for i in range(0, len(nums)):
            if i!=index:
                nums[i],nums[index] = nums[index], nums[i]
                permute(nums, i)
                nums[i],nums[index] = nums[index], nums[i]
        """
        def recursion(nums, index, tracker):
            if index == len(nums):
                result.append(list(nums))
            for i in range(index, len(nums)):
                nums[i],nums[index] = nums[index], nums[i]
                recursion(nums, index+1, tracker)
                nums[i],nums[index] = nums[index], nums[i]
            return
        recursion(nums,0, set())
        return result