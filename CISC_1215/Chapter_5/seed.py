import random

def run_seed(num):

  random.seed(num)

run_seed(6)

for i in range(5):

  print(random.random())

print()

for i in range(6):

  print(random.random())
