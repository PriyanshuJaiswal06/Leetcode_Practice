class Solution:
    def smallestIndex(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            num = nums[i]
            num_sum = 0
            while num>0:
                num_sum += num%10
                num //= 10

            if i == num_sum:
                return i
                break
        return -1