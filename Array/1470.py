class Solution:
    def shuffle(self, nums: list[int], n: int) -> list[int]:
        left = nums[0:n]
        right = nums[n:len(nums)]
        result = []
        for i, j in zip(left, right):
            result.append(i)
            result.append(j)
        return result