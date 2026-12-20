s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if len(s1) != len(s2):
    print("Not Isomorphic")
else:
    for i in range(len(s1)):
        if s1.index(s1[i]) != s2.index(s2[i]):
            print("Not Isomorphic")
            break
    else:
        print("Isomorphic")