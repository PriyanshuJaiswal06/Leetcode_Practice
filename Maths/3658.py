class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        sum_odd = 0
        sum_even = 0
        i = 1
        for i in range(1, 2*n+1):
            if i % 2 ==0:
                sum_even += i
            else:
                sum_odd += i
        a, b = sum_even, sum_odd
        while b!= 0:
            a, b = b, a%b
        return a        