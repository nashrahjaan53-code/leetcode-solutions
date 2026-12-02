class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        parent = list(range(n))
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py
        
        for a, b in pairs:
            union(a, b)
        
        # Group indices by root
        components = {}
        for i in range(n):
            root = find(i)
            if root not in components:
                components[root] = []
            components[root].append(i)
        
        # Build result
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            indices.sort()
            for i, c in zip(indices, chars):
                res[i] = c
        
        return ''.join(res)






        