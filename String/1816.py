class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        a = s.split(" ")
        res = a[0:k]
        res_str = ""
        for i in res:
            res_str += i
            res_str += " "
        return res_str.rstrip()