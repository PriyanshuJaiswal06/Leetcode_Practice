# Date-9 May 2026
# In this question we have to find the indices of the word in the words array who have the character x in it
# So, for that I initilise a indices named list to store all the indieces who fall under the condition
#     and then ran a loop for the len of the words and then checked the condition and appended all the possible values and 
# then returned it.


class Solution:
    def findWordsContaining(self, words: list[str], x: str) -> list[int]:
        indices = []
        for i in range(len(words)):
            if x in words[i]:
                indices.append(i)
        return indices
                