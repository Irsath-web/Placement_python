str1=input("Enter the string: ")
a=""

for i in str1:
    if i not in a:
        print(i,"=",str1.count(i))
        a+=i
print(a)        