class Solution:
    def largestOddNumber(self, num: str) -> str:
        for i, digit in enumerate(num[::-1]):
            if int(digit) % 2:
                return num[:len(num)-i]
        return ""