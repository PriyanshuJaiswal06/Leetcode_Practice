class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = ['a', 'e', 'i', 'o', 'u','A', 'E', 'I', 'O', 'U']
        count_a = 0
        count_b = 0
        s_len = len(s)
        a = s[0:int((s_len)/2)]
        b = s[int((s_len)/2): s_len]
        for i in a:
            if i in vowels:
                count_a += 1
        for j in b:
            if j in vowels:
                count_b += 1
        if count_a == count_b:
            return True
        else:
            return False