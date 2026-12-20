n = int(input("Enter an odd number: "))

if n <= 0 or n % 2 == 0:
    print("Enter a positive odd number")
else:
    a = [[0] * n for i in range(n)]

    i = 0
    j = n // 2

    for num in range(1, n * n + 1):
        a[i][j] = num

        row = (i - 1) % n
        col = (j + 1) % n

        if a[row][col] != 0:
            i = (i + 1) % n
        else:
            i = row
            j = col

    for i in range(n):
        for j in range(n):
            print(a[i][j], end="\t")
        print()