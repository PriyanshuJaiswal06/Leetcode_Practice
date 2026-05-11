 #Date- 11 may 2026
# In this question we have to find the sum of all digits of all the elements of a given array,
# and for that I made a digit named list to hold all the digits of all the element and then ran a loop over every element of 
# the array to find the digit of each element and then I appened them into a new array so that I can then reverse them before adding 
# them to the digit array to find the solution of the question,...
# and then I added all the element of the digit element to find the answer.
class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        digit = []
        for num in nums:
            num_dig = []
            while num>0:
                num_dig.append(num%10)
                num //= 10
            num_dig = num_dig[::-1]
            digit += num_dig
        return digit
    