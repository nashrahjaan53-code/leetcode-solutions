class Solution:
    def findFarmland(self, land):
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    # Find the bottom-right
                    x, y = i, j
                    while x + 1 < m and land[x + 1][j] == 1:
                        x += 1
                    while y + 1 < n and land[i][y + 1] == 1:
                        y += 1
                    res.append([i, j, x, y])
                    # Mark as visited
                    for a in range(i, x + 1):
                        for b in range(j, y + 1):
                            land[a][b] = 0
        return res

      


        
        