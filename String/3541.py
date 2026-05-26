class Solution:
    def maxFreqSum(self, s: str) -> int:
        vowel = ["a", "e", "i" ,"o", "u"]
        v_count = 0
        c_count = 0
        for i in s:
            if i in vowel:
                if s.count(i) >= v_count:
                    v_count = s.count(i)
            else:
                if s.count(i) >= c_count:
                    c_count = s.count(i)
        return v_count + c_count