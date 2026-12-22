s = input("Enter strings: ").split()

prefix = s[0] if s else ""

for i in s[1:]:
    while not i.startswith(prefix):
        prefix = prefix[:-1]

print("Longest common prefix:", prefix)