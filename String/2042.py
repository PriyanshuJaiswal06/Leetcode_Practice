class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        num = []
        
        words = s.split()
        for i in words:
            if i.isdigit():
                num.append(int(i))

        for i in range(len(num)-1):
            if num[i] >= num[i+1]:
                return False
        return True
