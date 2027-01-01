class Solution:
    def maxSubArray(self, nums):
        ms=float('-inf')
        cs=0
        for i in range(len(nums)):
            cs+=nums[i]
            ms=max(ms,cs)
            if cs < 0:
                cs=0
        return ms
        