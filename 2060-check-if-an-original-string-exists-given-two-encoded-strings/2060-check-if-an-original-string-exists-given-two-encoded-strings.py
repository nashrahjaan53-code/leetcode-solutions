class Solution:
    def possiblyEquals(self, s1, s2):
        n, m = len(s1), len(s2)
        memo = {}
        
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0
            if (i, j, diff) in memo:
                return memo[(i, j, diff)]
            
            res = False
            
            # Parse number from s1
            if i < n and s1[i].isdigit():
                num = 0
                k = i
                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff - num):
                        res = True
                        break
            # Parse number from s2
            elif j < m and s2[j].isdigit():
                num = 0
                k = j
                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff + num):
                        res = True
                        break
            elif diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)
            elif diff > 0:
                if i < n:
                    res = dfs(i + 1, j, diff - 1)
            else:  # diff < 0
                if j < m:
                    res = dfs(i, j + 1, diff + 1)
            
            memo[(i, j, diff)] = res
            return res
        
        return dfs(0, 0, 0)






        