#29. Count the number of words in a sentence.
string = input("Enter a string: ")
word_count = 1

for i in string:
    if i == " ":
        word_count += 1

print("Number of words:", word_count)