str1=input("Enter the sentence:")
list=str1.split()
temp=list[0]

for i in list:
    if len(i)<len(temp):
        temp=i
print("The shortest word in the sentence is:",temp)        