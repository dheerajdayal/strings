#45. Print all substrings of a given string.
s ="ab"

# Loop through all possible start and end indices
for i in range(len(s)):
    for j in range(i+1, len(s)+1):
        print(s[i:j])