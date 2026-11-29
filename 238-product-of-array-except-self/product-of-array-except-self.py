class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        lp,rp, result = 1,1,[1]*len(nums)
        for i, value in enumerate(nums):
            result[i] *= lp
            lp *= nums[i]
            result[len(nums)-1-i] *=rp
            rp *= nums[len(nums)-1-i]
        return result

