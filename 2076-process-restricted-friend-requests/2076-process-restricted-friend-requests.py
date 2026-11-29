class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        parent = list(range(n))
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        ans = []
        for u, v in requests:
            a = find(u)
            b = find(v)
            if a == b:
                ans.append(True)
                continue
            valid = True
            for x, y in restrictions:
                p = find(x)
                q = find(y)
                if (a == p and b == q) or (a == q and b == p):
                    valid = False
                    break
            ans.append(valid)
            if valid:
                parent[a] = b
        return ans