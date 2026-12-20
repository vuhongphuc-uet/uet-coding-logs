arr = list(map(int, input().split()))
max_len = 0

for x in arr:
  if (x+1) in arr:
    do_dai = arr.count(x) + arr.count(x+1)
    if do_dai > max_len:
      max_len = do_dai

print(max_len)