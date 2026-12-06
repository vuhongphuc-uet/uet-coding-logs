import sys
def index_of_k(arr, k):
  for i in range(len(arr)):
    if arr[i] == k:
      return i + 1
  return -1
    
data = sys.stdin.read().split()
if data:
  nums = list(map(int, data))
  arr = nums[:-1]
  k = nums[-1]
  print (index_of_k(arr, k))