# The isBadVersion API is already defined.
# You do not need to implement it.

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lt = 1
        rt = n
        while lt < rt:
            mid = (lt + rt) // 2
            if isBadVersion(mid):
                rt = mid
            else:
                lt = mid + 1
        return lt