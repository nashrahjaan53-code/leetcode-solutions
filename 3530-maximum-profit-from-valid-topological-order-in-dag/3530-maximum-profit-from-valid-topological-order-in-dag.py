class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u
        dp = [-1] * (1 << n)
        dp[0] = 0
        for mask in range(1 << n):
            if dp[mask] == -1:
                continue
            pos = bin(mask).count('1') + 1
            for i in range(n):
                if (mask >> i) & 1:
                    continue
                if (mask & need[i]) == need[i]:
                    new_mask = mask | (1 << i)
                    dp[new_mask] = max(dp[new_mask], dp[mask] + score[i] * pos)
        return dp[(1 << n) - 1]