a=input("Enter a string: ")
result=" "

for i in a:
    if i.islower():
        result+=i.upper()
    elif i.isupper():
        result+=i.lower()
    else:
        result+=i
print("Toggle case string:",result)                
