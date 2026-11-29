class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py
        ans = []
        for u, v in requests:
            pu, pv = find(u), find(v)
            if pu == pv:
                ans.append(True)
                continue
            # Check if union would violate
            # Temporarily
            old = parent[:]
            union(u, v)
            ok = True
            for x, y in restrictions:
                if find(x) == find(y):
                    ok = False
                    break
            if ok:
                ans.append(True)
            else:
                parent = old
                ans.append(False)
        return ans







        