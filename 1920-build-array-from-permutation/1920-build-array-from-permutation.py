class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        arr = [0]*len(nums)
        for i in range (len(nums)):
            arr[i]= nums[nums[i]]
        return arr    