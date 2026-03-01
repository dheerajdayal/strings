#40. Check if a string can form a palindrome by rearranging letters.
string=input("enter a string")
word=string.replace(""," ").lower()
frequency={}
for i in string:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
odd_count=0
for i in frequency:
    if frequency[i] %2 !=0:
        odd_count+=1
if odd_count <= 1:
      print("string is palindrom")
else:
    print("string is not palindrom")

