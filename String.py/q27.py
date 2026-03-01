#27. Check if two strings are anagrams.
s1=str(input("enter a first string"))
s2=str(input("enter a second string"))
s1.replace(" ","_").lower()
s1.replace(" ","_").lower()
if len(s1) !=len(s2):
    print("not anagrams")
else:
    count={}
for i  in s1:
    if i  in count:
     count[i]+=1
    else:
       count[i]=1
for i  in s2:
   if i in count:
        count[i]-=1
   else:
        print("not angrams")
        break
else:
    for value in count.values():
        if value!=0:
            print("not anahgrams")
            break
        else:
            print("angarams")

   
