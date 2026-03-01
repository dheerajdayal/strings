#41. Merge two strings by alternating characters from each.
str1=input("enter a string")
str2=input("enter a string")
merged=""
min_len=min(len(str1),len(str2))
for i in range(min_len):
    merged+=str1[i] + str2[i]
    merged+=str1[min_len:]+str2[min_len:]
print(merged)