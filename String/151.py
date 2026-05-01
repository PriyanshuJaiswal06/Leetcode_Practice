class Solution:
    def reverseWords(self, s: str) -> str:
        res = ""
        a =  s[::-1]
        words = a.split()
        for word in words:
            res += word[::-1] + " "
        return res.strip()