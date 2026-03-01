#16. Count the number of times a specific character appears in a string.
string=input("enter a string")
specific=input("enter a chracter ")
count=0
for i in string:
    if i == specific:
     count+=1
print(count)