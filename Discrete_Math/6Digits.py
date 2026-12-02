nums = list()
number = 100000
while (number <= 100999):
  if number % 9127 == 0:
    nums.append(number)
  number += 1
print("\n", nums, "\n")
