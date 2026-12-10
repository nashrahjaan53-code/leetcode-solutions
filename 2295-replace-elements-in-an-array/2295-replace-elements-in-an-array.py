class Solution:
    def arrayChange(self, nums, operations):
        pos = {}
        for i, x in enumerate(nums):
            pos[x] = i
        for old, new in operations:
            i = pos[old]
            nums[i] = new
            del pos[old]
            pos[new] = i
        return nums



        


        