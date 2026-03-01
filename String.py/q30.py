#30. Check if a string contains all vowels.
string=str(input("enter a string"))
vowels="AEIOUaeiou"
count=0
for i in string:
    if i in vowels:
        count+=1

print(f"string contain all vowels{count}")