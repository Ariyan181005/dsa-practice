class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        ans = float('inf')
        index = 0
        for i in range(n):
            left += nums[i]
            right = total - left
            avg1 = left // (i + 1)
            if i == n - 1:
                avg2 = 0
            else:
                avg2 = right // (n - i - 1)
            diff = abs(avg1 - avg2)
            if diff < ans:
                ans = diff
                index = i
        return index