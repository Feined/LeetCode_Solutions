class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        n = len(nums)
        inc = True
        dec = True
        for i in range(1,n):
            if nums[i] < nums[i-1]:
                inc = False
            if nums[i] > nums[i-1]:
                dec = False
        return inc or dec