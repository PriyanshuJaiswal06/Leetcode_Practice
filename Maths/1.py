
s1 = "abcdba"
s2 = "cabdab"
s1 = list(s1)
s2 = list(s2)
n = len(s1)
for i in range(n-1):
    for j in range(n-1):
        a = j - i
        if i<j and a%2 == 0:
            s1[i], s1[j] = s1[j], s1[i]
            print("".join(s1))
            
            if s1 == s2:
                break
    
s1 = "".join(s1) 
s2 = "".join(s2)
print(s1)        
print(s1 == s2)