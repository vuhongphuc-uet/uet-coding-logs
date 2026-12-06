import math
def is_perfect_number(x):
  if x <= 1:
    return False
  total = 1
  for i in range(2, math.isqrt(x) + 1):
    if x % i == 0:
      total += i
      if i != x // i:
        total += x // i
  return total == x
    # Add your code here

x = int(input())
print(is_perfect_number(x))