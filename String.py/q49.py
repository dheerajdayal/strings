#49. Remove all duplicate characters from a string.
s = "dheeraj dayal"
result = ""
seen = set()

for char in s:
    if char not in seen:
        result += char
        seen.add(char)

print(result)