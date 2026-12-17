class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)

        left = [2] * n
        right = [2] * n

        left[0] = 1
        right[n - 1] = 1

        # Step 1: Calculate left array
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        # Step 2: Calculate right array
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        # Step 3: Extend an existing sequence by one
        ans = min(n, max(left) + 1)

        # Step 4: Try changing each middle element
        for i in range(1, n-1):

            gap = nums[i+1] - nums[i-1]

            # Replacement must be an integer
            if gap % 2 != 0:
                continue

            d = gap // 2

            a = 1
            b = 1

            # Check left side
            if i >= 2 and nums[i-1] - nums[i-2] == d:
                a = left[i-1]

            # Check right side
            if i + 2 < n and nums[i+2] - nums[i+1] == d:
                b = right[i+1]

            # Combine both sides
            ans = max(ans, a + 1 + b)

        return ans





        