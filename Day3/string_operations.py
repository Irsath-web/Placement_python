a = input("Enter a string: ")

while True:
    print("\n----- STRING OPERATIONS -----")
    print("1. Find length")
    print("2. Uppercase")
    print("3. Lowercase")
    print("4. Reverse")
    print("5. Check palindrome")
    print("6. Count vowels and consonants")
    print("7. Count words")
    print("8. Replace word")
    print("9. Search substring")
    print("10. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Length:", len(a))

    elif choice == "2":
        print("Uppercase:", a.upper())

    elif choice == "3":
        print("Lowercase:", a.lower())

    elif choice == "4":
        print("Reversed string:", a[::-1])

    elif choice == "5":
        if a.lower() == a.lower()[::-1]:
            print("It is a palindrome")
        else:
            print("It is not a palindrome")

    elif choice == "6":
        vowels = 0
        consonants = 0

        for i in a.lower():
            if i.isalpha():
                if i in "aeiou":
                    vowels += 1
                else:
                    consonants += 1

        print("Vowels:", vowels)
        print("Consonants:", consonants)

    elif choice == "7":
        print("Number of words:", len(a.split()))

    elif choice == "8":
        b = input("Enter the old word: ")
        c = input("Enter the new word: ")
        a = a.replace(b, c)
        print("Updated string:", a)

    elif choice == "9":
        b = input("Enter substring to search: ")

        if b in a:
            print("Substring found")
        else:
            print("Substring not found")

    elif choice == "10":
        print("Program terminated successfully")
        break

    else:
        print("Invalid choice! Try again.")