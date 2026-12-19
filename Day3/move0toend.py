a=list(map(int,input("Enter the number :").split()))
b=[]

for i in a:
    if i!= 0:
        b.append(i)

for i in a:
    if i==0:
        b.append(i)
print(b)        
