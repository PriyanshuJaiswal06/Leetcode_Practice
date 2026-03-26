class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        string1 = ""
        string2 = ""
        for i in word1:
            string1 += i
        for i in word2:
            string2 += i
        return string1 == string2
    #something to push on the github, Don't have any new thing to do today, so...
    