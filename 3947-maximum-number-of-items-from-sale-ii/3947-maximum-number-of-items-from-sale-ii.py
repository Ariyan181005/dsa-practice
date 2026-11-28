class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * (n + 1)
        for f, p in items:
            cnt[f] += 1
        for i in range(1, n + 1):
            for j in range(i * 2, n + 1, i):
                cnt[i] += cnt[j]
        mn = min(p for f, p in items)
        arr = []
        for f, p in items:
            if p < 2 * mn and cnt[f] > 1:
                arr.append((p, cnt[f] - 1))
        arr.sort()
        ans = 0
        for p, c in arr:
            take = min(c, budget // p)
            ans += take * 2
            budget -= take * p
        ans += budget // mn
        return ans