class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        return max(
            nums[0]* nums[1] * 100000,
            nums[-1] * nums[-2] * 100000,
            nums[0] * nums[1] * (-100000),
            nums[-1] * nums[-2] * (-100000),
            nums[0] * nums[-1] * 100000,
            nums[0] * nums[-1] * (-100000)
        )


        