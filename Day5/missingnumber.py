a=list(map(int,input("Enter the numbers:").split()))
for i in range(1,len(a)+1):
    if i not in a:
        print("The missing number:",i)