class Solution:
    def findWordsContaining(self, words: list[str], x: str) -> list[int]:
        indices = []
        for i in range(len(words)):
            if x in words[i]:
                indices.append(i)
        return indices