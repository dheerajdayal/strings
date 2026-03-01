#10. Replace all spaces in a string with underscores _.
string=input("enter a string")
spaces=""
for i in string:
    if i !=(" ") and i !=("_"): 
        spaces+=i
        
        
print(spaces)

