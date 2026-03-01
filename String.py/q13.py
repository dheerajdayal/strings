#13. Print the string in reverse order using a loop.
string=input("enter a string")
reversed=""
for i in string :
    reversed=i+reversed
print(reversed)