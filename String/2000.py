class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        ind = 0
        for i in range(len(word)):
            if word[i] == ch:
                ind = i
                break
        pre = word[0:ind+1]
        rev = pre[::-1]+word[ind+1:len(word)]
        return rev