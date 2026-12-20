nums = eval(input())
m = int(input())

max = 0

for i in range(len(nums)):
  tong = 0
  for j in range(i, len(nums)):
    tong = tong + nums[j]
    du = tong % m
    if du > max:
      max = du

print(max)