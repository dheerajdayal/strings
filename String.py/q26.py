#26. Check if a string is a palindrome.
string=input("enteer a string")
orignal=string
reversed=""
for i in string:
    reversed=i+reversed
if orignal==reversed:
    print("string is palindrom")
else :
    print("string is not palindom")
print(reversed)