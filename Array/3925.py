class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        num_rev = nums[::-1]
        return nums + num_rev