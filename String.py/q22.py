#22. Swap the case of all letters in a string.
string=input("enter a string")
#result=string.swapcase()
#print(result)

result=""
for i  in string:
    if i.islower():
        result+=i.upper()
    elif i.isupper():
        result+=i.lower()
    else:
        result+=i
print(result)