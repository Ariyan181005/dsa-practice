class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        arr = list(freq.values())
        arr.sort()
        ans = 0
        while len(arr) > k:
            ans += arr[0]
            arr.pop(0)
        return ans