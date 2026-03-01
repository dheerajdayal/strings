#31. Print all uppercase letters from a string.
string=str(input("enter a string"))
upper_case=""
for i in string:
    if i.isupper():
        upper_case+=i
print(upper_case)
       