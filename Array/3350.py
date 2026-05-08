#leetcode question of 8 May where I had to find the smallest index where the sum of that index is equal to the index value.
#for that I simple ran a loop with i as a iterating value for the range of the len of the nums array and then find the 
# sum of the digit of that index and then compared it to the index value itself and when the loop encounter the first occurance of\
# this case, it return that index and break out of the loop completely, and it there is no such element in the array who follow this condition, it returns -1.
# 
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