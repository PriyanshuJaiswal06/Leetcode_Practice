class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        people = list(zip(names, heights))

        people.sort(key=lambda x: x[1], reverse=True)

        return [name for name, height in people]

#A comment 