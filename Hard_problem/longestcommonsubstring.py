s1=input("Enter the string :")
s2=input("Enter the string:")
longest=""

for i in range(len(s1)):
    for j in range(len(s2)):
        k=0

        while(i+k)<len(s1) and (j+k)<len(s2) and s1[i+k]==s2[j+k]:
            k+=1
        if k>len(longest):
            longest=s1[i:i+k]
print(longest)