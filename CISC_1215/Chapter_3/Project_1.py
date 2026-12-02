num = int(input("\nEnter a positive integer: "))

if (num <= 0):

    print("\nYou can only input positive integers.")

    exit(0)

if num % 2 == 0 and num % 3 == 0 and num % 5 == 0:

    print("\nThe number is magic!")

else:

    print("\nThe number is not magic.")
