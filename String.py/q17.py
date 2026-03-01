#17. Find the index of the first occurrence of a character.
'''string=input("enter a string")
word=input("entere word that yoouu have find ")
index=string.find(word)
if index!=-1:
    print("found in inndex",index)
else:
    print("not fond it")'''


#
string=input("enter a string")
word=input("entere word that yoouu have find ")
index=-1
for i in range(len(string)-len(word)+1):
    if string[i:i+len(word)]==word:
        index=i
        break
if index != -1:
    print("found the word",index)
else:
    print("not found")