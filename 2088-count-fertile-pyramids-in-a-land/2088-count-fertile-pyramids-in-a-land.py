class Solution:
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])
        def count(g):
            f = [[0] * n for _ in range(m)]
            ans = 0
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if g[i][j] == 0:
                        f[i][j] = -1
                    elif i == m - 1 or j == 0 or j == n - 1:
                        f[i][j] = 0
                    else:
                        f[i][j] = min(f[i + 1][j - 1], f[i + 1][j], f[i + 1][j + 1]) + 1
                        ans += f[i][j]
            return ans
        # Pyramid (apex top)
        ans = count(grid)
        # Inverse: flip the grid vertically
        inv = grid[::-1]
        ans += count(inv)
        return ans





        