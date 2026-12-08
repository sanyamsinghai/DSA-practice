class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pref = [0] * len(nums)
        suff = [0] * len(nums)

        ans_ind = 0
        ans = float("inf")

        for i in range(1, len(nums)):
            pref[i] = pref[i - 1] + nums[i - 1]

        for i in range(len(nums) - 2, -1, -1):
            suff[i] = suff[i + 1] + nums[i + 1]

        for i in range(len(nums)):
            left = (pref[i] + nums[i]) // (i + 1)

            if i == len(nums) - 1:
                right = 0
            else:
                right = suff[i] // (len(nums) - i - 1)

            temp = abs(left - right)

            if temp < ans:
                ans = temp
                ans_ind = i

        return ans_ind
