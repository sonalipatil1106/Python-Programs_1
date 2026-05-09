def mirror_str(s):
    result=""
    i=len(s)-1
    while i>=0:
        result=result+s[i]
        i=i-1
    return s+result

s=input("Enter a string:")
print("After mirroring a string:",mirror_str(s))