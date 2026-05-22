class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        position = []
        for i in range(len(nums)):
            if nums[i] == target:
                position.append(i)
        if len(position)<1:
            return [-1,-1]
        else:
            return [position[0],position[-1]]