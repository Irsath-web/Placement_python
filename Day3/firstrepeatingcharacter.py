s = input("Enter a string: ")

for i in s:
    if s.count(i) > 1:
        print("First repeating character:", i)
        break
else:
    print("No repeating character")