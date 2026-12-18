class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        ans = 0

        for el in nums:
            cnt = 0
            total = 0

            for j in range(1, int(el ** 0.5) + 1):
                if el % j == 0:
                    other = el // j

                    cnt += 1
                    total += j

                    if other != j:
                        cnt += 1
                        total += other

                    if cnt > 4:
                        break

            if cnt == 4:
                ans += total

        return ans