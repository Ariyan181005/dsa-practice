class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        graph1 = [[] for _ in range(n)]
        graph2 = [[] for _ in range(m)]
        indegree1 = [0] * n
        indegree2 = [0] * m
        groups = [[] for _ in range(m)]
        for i in range(n):
            groups[group[i]].append(i)
            for j in beforeItems[i]:
                if group[i] == group[j]:
                    graph1[j].append(i)
                    indegree1[i] += 1
                else:
                    graph2[group[j]].append(group[i])
                    indegree2[group[i]] += 1
        def topo(graph, indegree, nodes):
            q = []
            for i in nodes:
                if indegree[i] == 0:
                    q.append(i)
            ans = []
            while q:
                x = q.pop(0)
                ans.append(x)
                for y in graph[x]:
                    indegree[y] -= 1
                    if indegree[y] == 0:
                        q.append(y)
            return ans
        group_order = topo(graph2, indegree2, list(range(m)))
        if len(group_order) != m:
            return []
        ans = []
        for g in group_order:
            item_order = topo(graph1, indegree1, groups[g])
            if len(item_order) != len(groups[g]):
                return []
            ans.extend(item_order)
        return ans