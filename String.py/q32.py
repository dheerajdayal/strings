#32. Print all digits from a string.
string=str(input("enter a string"))
upper_case=""
for i in string:
    if i.isdigit():
        upper_case+=i
print(upper_case)
       