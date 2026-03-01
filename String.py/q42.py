#42. Convert a string to a list of ASCII values.
string = input("Enter a string: ")
ascii_list = []

for char in string:
    ascii_list.append(ord(char))  

print("List of ASCII values:", ascii_list)