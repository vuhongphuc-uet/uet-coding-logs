ds1 = list(map(int, input().split()))
ds2 = list(map(int, input().split()))
ds3 = []
for i in ds1:
  if i in ds2:
    ds3.append(i)
print(ds3)