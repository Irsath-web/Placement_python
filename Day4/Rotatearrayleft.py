str1=list(map(int,input("Enter the numbers:").split()))
k=int(input("Enter k :"))
n=len(str1)

if n > 0:
    k%=n

    left_arr=str1[:]
    for l,r in[(0,k-1),(k,n-1),(0,n-1)]:
        while l<r:
            left_arr[l],left_arr[r]=left_arr[r],left_arr[l]
            l+=1    
            r-=1
    print ("Rotated array:",left_arr)      
