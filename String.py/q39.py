#39. Find the shortest word in a sentence.
string=input("enter a sentence")
word=string.split()
shortest_word=([0])
mini_lenth=len(word[0])
for word in word:
    if len(word) < mini_lenth:
        mini_lenth=len(word)
        shortest_word=word
print(f"{shortest_word}{mini_lenth}")