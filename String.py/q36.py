
#36. Reverse each word in a sentence individually.
string=str(input("enter a string"))
words=string.split()
reversed_word=[]
for i in string:
    reversed_word.append(words[::-1])
result=" ".join(reversed_word)
print(result)