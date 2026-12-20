n = int(input("Enter a number: "))

a = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
b = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

roman = ""

if 1 <= n <= 3999:
    for i in range(len(a)):
        while n >= a[i]:
            roman += b[i]
            n -= a[i]

    print("Roman Number:", roman)
else:
    print("Enter a number between 1 and 3999")