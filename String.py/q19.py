#19. Check if the string contains only alphabet characters.
string=input("enter a string")
only_aplh=True
for i in string:
    if not i.isalpha():
     only_aplh=False
     break
if only_aplh:
 print("string only contntnt aplbat")
else:
 print("strinf not contain aplhabet")