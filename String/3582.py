class Solution:
    def generateTag(self, caption: str) -> str:
        tag = "#"
        a = caption.split()
        for i in range(len(a)):
            if i<1:
                tag += a[i].lower()
            else:
                tag += a[i].title()
        if len(tag) > 100:
            tag = tag[0:100]
        return tag
