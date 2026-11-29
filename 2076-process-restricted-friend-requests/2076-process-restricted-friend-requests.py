class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        size = [1] * n
        blocked = [set() for _ in range(n)]
        for u, v in restrictions:
            if u != v:
                blocked[u].add(v)
                blocked[v].add(u)
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        ans = []
        append = ans.append
        for a, b in requests:
            ra = find(a)
            rb = find(b)
            if ra == rb:
                append(True)
                continue
            if rb in blocked[ra]:
                append(False)
                continue
            append(True)
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            if blocked[rb]:
                ba = blocked[ra]
                for x in blocked[rb]:
                    if x != ra:
                        ba.add(x)
                        bx = blocked[x]
                        bx.discard(rb)
                        bx.add(ra)
                blocked[rb].clear()
        return ans