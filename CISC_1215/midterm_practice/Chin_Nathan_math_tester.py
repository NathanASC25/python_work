import random

# The display_menu() function lists out the choices that a user may choose for continuing with the program

'''
Display Menu IPO:

Input: None

Process: Displays menu options

Output: Program options for user to select


'''

def display_menu():

  print("\nMath Skills Tester\n")

  print("  1. Addition\n")

  print("  2. Subtraction\n")

  print("  3. Multiplication\n")

  print("  4. Exit\n")

'''
The check answer function takes the answer of the created problem, then the randomly generated numbers and operation symbol for printing purposes. A loop is ran to check that the user takes within three attempts to answer the problem correctly. If the problem is not answered correctly within the three attempts, the conditional statements that occur after the while loop will tell otherwise.

'''

'''
Function: Check Answer

Input: The answer to the created problem, both the randomly generated numbers, and the operation symbol

Process: Run a while loop that tracks the user's three attempts and display the question.

Output: A loop of the question prompt, allowing three tries total. Then, judging whether the user's answer is correct or not and potentially revealing the correct answer once the loop is finished.

'''

def check_answer(answer, rand_num_1, rand_num_2, operation_symbol):

  # Number of attempts starts at 1 to represent the first attempt

  num_attempts = 1

  while (user_answer := int(input(f"\nWhat is {rand_num_1} {operation_symbol} {rand_num_2}? "))) != answer and num_attempts < 3:

    '''if user_answer == answer:

      print("\nCorrect! Great job!\n")

      break

    else:'''

    print("\nSorry, that answer is incorrect. Try again.\n")

    num_attempts += 1

  if user_answer == answer:

    print("\nCorrect! Great job!\n")

  else:

    print(f"\nYou have used all three attempts. The correct answer is {answer}.\n")


'''
The generate_problem_and_ask_question function takes a numerical user input between 1 to 3, corresponding to the menu choices for addition, subtraction, or multiplication. There are two random integers generated within the function with a range between 0 to 100, inclusive. The choice number affects the answer value and operation symbol that is passed to the check answer function. The function returns two values: the answer of the created problem and the value returned from the check answer function in the respective order.

'''

'''
Function: Generate Problem and Ask Question

Input: Choice Number (Numerical)

Process: Generate two random integers within the range 0 to 100, inclusive, and determine the answer and operation symbol based on user choice for a problem.

Output: Call to the check answer function

'''

def generate_problem_and_ask_question(choice_num):

  rand_num_1 = random.randint(0, 100)

  rand_num_2 = random.randint(0, 100)

  answer = None

  operation_symbol = None

  if choice_num == 1:

    answer = rand_num_1 + rand_num_2

    operation_symbol = "+"

  if choice_num == 2:

    answer = rand_num_1 - rand_num_2

    operation_symbol = "-"

  if choice_num == 3:

    answer = rand_num_1 * rand_num_2

    operation_symbol = "*"

  check_answer(answer, rand_num_1, rand_num_2, operation_symbol)

 # * Exceptions not utilized to warn user to only enter numerical values

'''
The main function runs an indefinite while loop to keep the program running, unless the user chooses to exit or enters an input that can't convert to a number, as stated that exceptions can't handle non-convertible input. Users are explicity asked to choose between numbers 1 through 4 to enter a specific program pathway. If a user initially enters a number other than 1 through 4 without solving any problems, the program states the choice is invalid but the user is given another opportunity to enter a valid choice. After answering the problem correctly or finishing all three attempts incorrectly, they are prompted with a yes or no question on whether they want another problem. A yes will list the menu choices again, whereas a no or unknown numerical input will end the program; a string, non-convertible input will crash the program of course.

'''

'''
Main Function IPO

Input: None

Process: Runs a while loop that keeps the entire program flow running and displays actions a user can take; Conditionals and actions are decisively executed based on user input

Output: Application flow

'''

def main():

  running = True

  while running:

    display_menu()

    choice_num = int(input("Enter your choice (Numbers 1 through 4): "))

    if choice_num > 0 and choice_num < 4:

      # Number of attempts starts at 1 to represent the first attempt 

      # Previously generate problem function returned values but now it is void
    
      '''answer, num_attempts = ''' 

      generate_problem_and_ask_question(choice_num)

      # Player uses all three attempts, whilst still not entering the correct answer

      '''if num_attempts == 3:

        print(f"\nYou have used all three attempts. The correct answer is {answer}.\n")'''

      # Player enters correct answer on first try

      '''else:

        print("\nCorrect! Great job!\n")'''

      continue_option = input("\nWould you like another problem? (Y/N): ")

      if continue_option == "Y" or continue_option == "y":

        continue

      elif continue_option == "N" or continue_option == "n":

        running = False

        print("\nThank you for using the Math Skills Tester. Goodbye!\n")

      else:

        running = False

        print("\nInvalid choice. Ending program.\n")

    else:

      if choice_num == 4:

        running = False

        print("\nThanks for using the Math Skills Tester! Exiting.\n")

      else:

        print("\nInvalid choice.\n")

# Program entrypoint

if __name__ == "__main__":

  main()
