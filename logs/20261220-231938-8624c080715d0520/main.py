nums = list(map(int, input().split()))
kq = []
for i in range(len(nums)):
  dem = 0
  for j in range(i + 1, len(nums)):
    if nums[j] < nums[i]:
      dem += 1
  kq.append(dem)

print(kq)