a = list(map(int, input("Enter array elements: ").split()))

a = sorted(set(a))
count = 1
longest = 1

for i in range(1, len(a)):
    if a[i] == a[i - 1] + 1:
        count += 1
    else:
        count = 1

    longest = max(longest, count)

print("Longest consecutive sequence length:", longest if a else 0)