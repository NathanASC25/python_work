AMOUNT_OF_BEARS = int(input("Enter the number of polar bears: "))
DAILY_RATION_PER_BEAR = float(input("Enter the daily food ration per bear: "))
total_food = AMOUNT_OF_BEARS * DAILY_RATION_PER_BEAR * 30
print(f"The food consumed is {total_food:,.1f} kg.")
