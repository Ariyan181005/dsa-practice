class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        result =[]
        # invidualize ungrouped tasks
        next_group = m
        for i in range(len(group)):
            if group[i] == -1:
                group[i] = next_group
                next_group+=1
        m = next_group
        # create group graph
        group_graph = [set() for i in range(m)]
        for i in range(n):
            task_group = group[i]
            for j in beforeItems[i]:
                if task_group != group[j]:
                    group_graph[task_group].add(group[j])
        # search for cicles
        white = 1
        gray = 2
        black = 3
        def dfs(node, graph,topo):
            colors[node] = gray
            for i in graph[node]:
                if colors[i] == gray:
                    return False
                if colors[i] == white:
                    if not dfs(i, graph, topo):
                        return False
            colors[node] = black
            topo.append(node)
            return True
        # tasks
        colors =[white] * n
        tasks_topological = []
        for i in range(n):
            if colors[i] != white:
                continue
            if not dfs(i, beforeItems, tasks_topological):
                return []
        # groups
        colors =[white] * m
        groups_topological = []
        for i in range(m):
            if colors[i] != white:
                continue
            if not dfs(i, group_graph,groups_topological):
                return []
        dic = {}
        for i in tasks_topological:
            if not dic.get(group[i]):
                dic[group[i]] = [i]
                continue
            dic[group[i]].append(i)
        for i in groups_topological:
            if dic.get(i):
                result.extend(dic[i])
        return result