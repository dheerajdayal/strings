#34. Remove all punctuation marks from a string.
import string
text=str(input("enter a string"))
removed=''
for i in text:
    if i  not in string.punctuation:
        removed+=i
print(removed)
