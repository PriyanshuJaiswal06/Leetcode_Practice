

def modify(s):
    s = list(s)
    for i in range(len(s)):
        if s[i] == "?":
            for j in "abcdefghijklmnopqrstuvwxyz":
                if (i > 0 and s[i-1] == j):
                    continue
                if (i < len(s)-1 and s[i+1] == j):
                    continue
                s[i] = j
                break
    return "".join(s)
s = "?zs"
print(modify(s))
        

