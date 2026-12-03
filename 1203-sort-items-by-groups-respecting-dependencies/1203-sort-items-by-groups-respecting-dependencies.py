class Solution:
    def sortItems(self, n, m, group, beforeItems):
        # Assign unique group to items with -1
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        
        # Graph for items and groups
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m
        
        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1
                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1
        
        def topo_sort(graph, indegree):
            from collections import deque
            q = deque([i for i in range(len(indegree)) if indegree[i] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == len(indegree) else []
        
        item_order = topo_sort(item_graph, item_indegree[:])
        if not item_order:
            return []
        group_order = topo_sort(group_graph, group_indegree[:])
        if not group_order:
            return []
        
        # Group the items by their group in the item_order
        from collections import defaultdict
        group_items = defaultdict(list)
        for item in item_order:
            group_items[group[item]].append(item)
        
        # Build final order according to group_order
        result = []
        for g in group_order:
            result.extend(group_items[g])
        return result








        