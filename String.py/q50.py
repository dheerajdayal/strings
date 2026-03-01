#50. Implement your own version of startswith() without using the built-in method.
def my_startswith(string, prefix):
    if len(prefix) > len(string):
        return False
    for i in range(len(prefix)):
        if string[i] != prefix[i]:
            return False
    return True

# Example usage
s = "hello world"
print(my_startswith(s, "hello"))  # True
print(my_startswith(s, "world"))  # False