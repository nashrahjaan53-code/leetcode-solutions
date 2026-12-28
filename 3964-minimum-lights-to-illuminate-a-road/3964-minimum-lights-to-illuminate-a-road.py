class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1
        covered = [0] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0
        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue
            # start of dark segment
            j = i
            while j < n and not covered[j]:
                j += 1
            # dark from i to j-1, length k = j - i
            k = j - i
            ans += (k + 2) // 3
            i = j
        return ans


        
        