class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        '''
        APPROACH 1
        hash = {}
        for i in range(len(nums)):
            if nums[i] not in hash.keys():
                hash[nums[i]] = 1
            else: return True
        return False
        '''
        #APPROACH 2
        return len(set(nums)) < len(nums)