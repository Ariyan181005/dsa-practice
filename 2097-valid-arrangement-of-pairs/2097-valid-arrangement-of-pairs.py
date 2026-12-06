class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = {}
        degree = {}
        for u, v in pairs:
            if u not in graph:
                graph[u] = []
            graph[u].append(v)
            degree[u] = degree.get(u, 0) + 1
            degree[v] = degree.get(v, 0) - 1
        start = pairs[0][0]
        for node in degree:
            if degree[node] == 1:
                start = node
                break
        stack = [start]
        path = []
        while stack:
            node = stack[-1]
            if node in graph and graph[node]:
                nxt = graph[node].pop()
                stack.append(nxt)
            else:
                path.append(stack.pop())
        path.reverse()
        ans = []
        for i in range(len(path) - 1):
            ans.append([path[i], path[i + 1]])
        return ans