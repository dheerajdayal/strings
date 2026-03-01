#48. Find the most frequent character in a string.
from collections import Counter

s = "dheerj dayalishchjcbhcbjhcb good boy and thayt person"
counter = Counter(s)

# Find the character with the highest frequency
most_common_char, frequency = counter.most_common(1)[0]

print(f"Most frequent character: '{most_common_char}' with frequency {frequency}")