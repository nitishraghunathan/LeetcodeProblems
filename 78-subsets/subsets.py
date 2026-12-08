class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        def recursion(nums, index, new_array):
            if index == len(nums):
                result.append(list(new_array))
                return
            recursion(nums, index+1, new_array)
            new_array.append(nums[index])
            recursion(nums, index+1, new_array)
            new_array.pop()
            return
        recursion(nums, 0, [])
        return result
            

        