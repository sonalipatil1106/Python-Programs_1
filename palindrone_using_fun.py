def is_palindrome(s):
    temp=s
    result=""
    i=len(s)-1
    while i>=0:
        result=result + s[i]
        i=i-1
    if result == temp:
        print("Palindrome")
    else:
        print("Not a Palindrome")

s=input("Enter a string:")
is_palindrome(s)
