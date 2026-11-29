class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left_product = [1]*len(nums)
        for index in range(1, len(nums)):
                left_product[index] = nums[index-1]*left_product[index-1]
        r_product = 1
        for index in range(len(nums)-2, -1,-1):
            r_product *= nums[index+1]
            left_product[index] *=r_product 
        return left_product

