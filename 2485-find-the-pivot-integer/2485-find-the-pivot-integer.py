class Solution:
    def pivotInteger(self, n: int) -> int:
        total = n * (n + 1) // 2
        temp = 0
        for i in range(1, n + 1):
            temp += i
            if temp == total - temp + i:
                return i

        return -1
