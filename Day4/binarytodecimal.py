num=input("Enter the binary number:")
decimal=int(num,2)
print("The decimal number is:",decimal)

'''
n = input("Enter binary number: ")

decimal = 0
power = 0

for i in range(len(n) - 1, -1, -1):
    decimal = decimal + int(n[i]) * (2 ** power)
    power = power + 1

print("Decimal:", decimal)
'''