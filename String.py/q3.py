#3. Count the number of characters in a string.
string=str(input("enter a string"))
count=0
for i in string:
    if i.isalpha():
        count+=1
print(count)