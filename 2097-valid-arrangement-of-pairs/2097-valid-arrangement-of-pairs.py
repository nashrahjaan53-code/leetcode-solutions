class Solution:
    def validArrangement(self, pairs):
        graph = {}
        indeg = {}
        outdeg = {}
        for u, v in pairs:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)
            outdeg[u] = outdeg.get(u, 0) + 1
            indeg[v] = indeg.get(v, 0) + 1
            if v not in graph:
                graph[v] = []
            if u not in indeg:
                indeg[u] = 0
            if v not in outdeg:
                outdeg[v] = 0
        
        start = pairs[0][0]
        for node in outdeg:
            if outdeg.get(node, 0) - indeg.get(node, 0) == 1:
                start = node
                break
        
        path = []
        stack = [start]
        while stack:
            u = stack[-1]
            if graph[u]:
                v = graph[u].pop()
                stack.append(v)
            else:
                path.append(stack.pop())
        path.reverse()
        
        res = []
        for i in range(len(path) - 1):
            res.append([path[i], path[i + 1]])
        return res





        