str1=input("Enter a string:")
max_count=0
max_char=""

for i in str1:
    count=str1.count(i)

    if count>max_count:
        max_count=count
        max_char=i

print("maximum frequency character:",max_char)
print("maximum frequency:",max_count)