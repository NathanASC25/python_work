def example_0(a, b=6, *, c = 7, d = 7):

  return a + b + c + d

num_0 = example_0(1, b=3, c=10)

print(f"\nnum_0 = {num_0}\n")

'''

Expectation: num_0 = 10


'''
