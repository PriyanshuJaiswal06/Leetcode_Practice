#Date - 10 May 2026 
# In this question, we have to find the smallest number which is both divisible by n and 2.
# And for that I ran an iteration of the range(0 and upper+1), where upper is the multiplication of n *2,
#     and initilise a int varibale with 0, to hold the smallest number, and in the loop, used a break statement
# to end the iteration after getting the first valuem, and return it.

# And for the second solution, I simple checked whether the n is even or odd, and
#     according to that, returned n, when n is even, and returned n*2 when n is odd.


class solution:
    def smallestEvenMultiple(self, n: int) -> int:
        smallest = 0
        upper = n * 2
        for i in range(1, upper+1):
            if i%2==0 and i%n==0:
                smallest = i
                break
        return smallest
    
class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2== 0:
            return n
        else:
            return 2*n