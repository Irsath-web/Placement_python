str1=input("Enter the string: ")
print(str1)
digits=""
for i in str1:
    if i.isdigit():
        digits+=i
print("Digits in the string:", digits)