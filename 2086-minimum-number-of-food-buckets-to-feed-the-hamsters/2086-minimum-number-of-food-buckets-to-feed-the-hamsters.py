class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        used = [False] * n
        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and used[i - 1]:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    used[i + 1] = True
                    ans += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    used[i - 1] = True
                    ans += 1
                else:
                    return -1
        return ans