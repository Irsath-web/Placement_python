a=list(map(int,input("Enter the numbers:").split()))
i=0
profit=0

while i<len(a)-1:
    if a[i]<a[i+1]:
        profit=profit+(a[i+1]-a[i])
    i+=1
print("maximum profit:",profit)