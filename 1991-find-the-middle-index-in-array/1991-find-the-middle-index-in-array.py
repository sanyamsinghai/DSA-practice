class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        temp = 0
        for i in range(len(nums)):
            temp += nums[i]
            if temp == total:
                return i
            else:
                total -= nums[i]
        return -1
