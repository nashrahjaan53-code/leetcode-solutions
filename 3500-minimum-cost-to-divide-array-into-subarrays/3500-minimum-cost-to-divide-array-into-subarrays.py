class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)

        pre_nums = [0] * (n + 1)
        pre_cost = [0] * (n + 1)

        for i in range(n):
            pre_nums[i + 1] = pre_nums[i] + nums[i]
            pre_cost[i + 1] = pre_cost[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                curr = pre_nums[i] * (pre_cost[i] - pre_cost[j])
                extra = k * (pre_cost[n] - pre_cost[j])

                dp[i] = min(dp[i], dp[j] + curr + extra)

        return dp[n]
        