a=list(map(int,input("Enter the numbers:").split()))
even=[]
odd=[]

for i in a:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Even numbers:",even)
print("Odd numbers:",odd)
            