first_color = input("\nEnter the first color: ").lower()

second_color = input("\nEnter the second color: ").lower()

if not(first_color == "red" or first_color == "green" or first_color == "yellow" or first_color == "purple" or first_color == "blue" or first_color == "orange") or not(second_color == "red" or second_color == "green" or second_color == "yellow" or second_color == "purple" or second_color == "blue" or second_color == "orange"):

    print("\nYou did not enter one of red, orange, yellow, green, blue, or purple")

    # Command to end program early

    exit(0)

if first_color == "red" and second_color == "green" or  first_color == "green" and second_color == "red":

    print("\nThe two colors are complementary")

elif first_color == "yellow" and second_color == "purple" or first_color == "purple" and second_color == "yellow":

    print("\nThe two colors are complementary")

elif first_color == "blue" and second_color == "orange" or first_color == "orange" and second_color == "blue":

    print("\nThe two colors are complementary")

else:

    print("\nThe two colors are not complementary")

'''

Accepted Pearson Program:

first_color = input("\nEnter the first color: ").lower()

second_color = input("\nEnter the second color: ").lower()

end_early = False

if not(first_color == "red" or first_color == "green" or first_color == "yellow" or first_color == "purple" or first_color == "blue" or first_color == "orange") or not(second_color == "red" or second_color == "green" or second_color == "yellow" or second_color == "purple" or second_color == "blue" or second_color == "orange"):

    print("\nYou did not enter one of red, orange, yellow, green, blue or purple")

    # Check to end program early or validity to print statements

    end_early = True

if not end_early:

    if first_color == "red" and second_color == "green" or  first_color == "green" and second_color == "red":

        print("\nThe two colors are complementary")

    elif first_color == "yellow" and second_color == "purple" or first_color == "purple" and second_color == "yellow":

        print("\nThe two colors are complementary")

    elif first_color == "blue" and second_color == "orange" or first_color == "orange" and second_color == "blue":

        print("\nThe two colors are complementary")

    else:

        print("\nThe two colors are not complementary")

'''
