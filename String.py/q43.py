#43. Convert a list of ASCII values back to a string.
ascii_list = [104, 101, 108, 108, 111]
string = ""

for value in ascii_list:
    string += chr(value)  #

print("Converted string:", string)