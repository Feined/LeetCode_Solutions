class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)
        '''
        Naive APPROACH
        return nums.index(max(nums))
        '''
        '''
        APPROACH - 1 -> O(N2)
        for i in range(n):
            if (i==0 and nums[i]>nums[i+1]) or (i==n-1 and nums[i]>nums[i-1]):
                return i
            else:
                if nums[i]>nums[i-1] and nums[i]>nums[i+1]:
                    return i
        '''
        # APPROACH - 2
        if n==1: return 0
        if nums[0]>nums[1]: return 0
        if nums[n-1]>nums[n-2]: return n-1
        low = 1
        high = n-2
        while low<=high:
            mid = (low+high)//2
            if nums[mid]>nums[mid+1] and nums[mid]>nums[mid-1]:
                return mid
            elif nums[mid-1]<nums[mid]<nums[mid+1]:
                low = mid+1
            else:
                high = mid-1
        return -1
