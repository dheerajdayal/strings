#20. Check if the string contains only digits.
string=input("enter a string")
only_aplh=True
for i in string:
    if not i.isdigit():
     only_aplh=False
     break
if only_aplh:
 print("string only contntn digit")
else:
 print("strinf not contain digit")