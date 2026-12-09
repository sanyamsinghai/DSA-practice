class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        ans = float("inf")
        j = 0
        temp = 0
        for i in range(len(nums)):
            temp += nums[i]
            if temp >= target:
                while temp >= target:
                    ans = min(ans, i - j + 1)
                    temp -= nums[j]
                    j += 1
        if ans == float("inf"):
            return 0
        return ans
