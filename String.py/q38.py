#38. Find the longest word in a sentence.
string=input("enter a string")
word=string.split()
longest_word=""
max_length=0
for word in word:
    if len(word) > max_length:
        max_length=len(word)
        longest_word=word
print(f"{longest_word}{max_length}")

