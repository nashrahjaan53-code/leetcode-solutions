class Solution:
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 1:
            return n
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                left[i] = left[i-1] + 1
        right = [1] * n
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                right[i] = right[i+1] + 1
        ans = max(left)
        for i in range(n):
            if 0 < i < n-1:
                if nums[i-1] <= nums[i+1]:
                    ans = max(ans, left[i-1] + 1 + right[i+1])
                ans = max(ans, left[i-1] + 1, 1 + right[i+1])
            elif i == 0:
                if n > 1:
                    ans = max(ans, 1 + right[1])
            else:
                ans = max(ans, left[n-2] + 1)
        return ans





        