#18. Check if the string is alphanumeric.
string = input("Enter a string: ")

flag = True

for ch in string:
    if not ((ch >= 'a' and ch <= 'z') or 
            (ch >= 'A' and ch <= 'Z') or 
            (ch >= '0' and ch <= '9')):
        flag = False
        break

if flag:
    print("The string is alphanumeric")
else:
    print("The string is not alphanumeric")



#string = input("Enter a string: ")

if string.isalnum():
    print("It is alphanumeric")
else:
    print("Not alphanumeric")