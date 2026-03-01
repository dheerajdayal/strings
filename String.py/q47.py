#47. Check if a string contains only unique characters.
s = str(input("enter a string"))

if len(s) == len(set(s)):
    print("All characters are unique")
else:
    print("There are repeated characters")