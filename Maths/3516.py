class Solution:
    def findClosest(self, x: int, y: int, z: int) -> int:
        a = abs(z-x)
        b = abs(y-z)
        if a != b:
            if a<b:
                return 1
            else:
                return 2
        else:
            return 0
        