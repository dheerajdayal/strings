#37. Count the frequency of each character in a string.
string=input("enter a string")
frequency ={}
for i in string:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1
print(frequency)
