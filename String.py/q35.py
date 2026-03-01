#35. Replace all occurrences of one word with another.
string=str(input("enter a string"))
old_word=input("enter a worrd that you remove frome sentence")
new_word=input("enter a new word that you add ")
update=string.replace(old_word,new_word)
print(f"new ssentence is{update}")