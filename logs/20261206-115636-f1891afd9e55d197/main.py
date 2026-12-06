def uses_only(word, available):
  return set(word.lower()) <= set(available.lower())
    # Add your code here

def uses_all(word, required):
  return set(required.lower()) <= set(word.lower())
  
    # Add your code here
try:
  word = input().strip()
  letters = input().strip()
  print(uses_only(word, letters))
  print(uses_all(word, letters))
except E0FError:
  pass