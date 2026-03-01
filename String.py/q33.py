#33. Check if a string is numeric and positive.
string=input("enter a strng")
numeric=""
for i in string:
    if i.isdigit():
        numeric+=i
if numeric>"0":
    print("string is numeric na df positive")
else:
    print("not numeric")


#second finding on chatgpt
string = input("Enter a string: ")

is_numeric = True

for ch in string:
    if ch < '0' or ch > '9':  
        is_numeric = False
        break

if is_numeric and string != "" and int(string) > 0:
    print("String is numeric and positive")
else:
    print("String is not numeric and positive")

