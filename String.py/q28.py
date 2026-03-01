#28. Count the number of vowels and consonants in a string.
string=input("enter a string")
vowel_count=0
consonants=0
vowels="AEIOUaeiou"
for i in string:
    if i.isalpha():
      if i in vowels:
        vowel_count+=1
      else:
        consonants+=1
print("number of vowels",vowel_count)
print("number of  consonants",consonants)


