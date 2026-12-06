def is_isomorphic(a, b):
  return len(set(zip(a, b))) == len(set(a)) == len(set(b))
try:
  a, b = input().split()
  print(is_isomorphic(a, b))
except E0FError:
  pass