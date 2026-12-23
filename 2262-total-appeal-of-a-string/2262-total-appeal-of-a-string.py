class Solution(object):
    def appealSum(self, s):
        n = len(s)
        last = [-1] * 26
        ans = 0
        cur = 0
        for i, c in enumerate(s):
            idx = ord(c) - ord('a')
            cur += i - last[idx]
            ans += cur
            last[idx] = i
        return ans


       
        