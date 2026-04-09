class Solution:
    def arraySign(self, nums: list[int]) -> int:
        prod = 1
        value = 0
        for i in nums:
            prod *= i 
        if prod == 0:
            return 0
        if prod != 0:
            value = prod// abs(prod)
        return value 