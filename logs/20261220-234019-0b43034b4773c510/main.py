N = int(input())
T = int(input())

so_ngay = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if T < 1 or T > 12 or N < 1 or N > so_ngay[T-1]:
  print('invalid')
else:
  tong_ngay = 0
  for i in range(T - 1):
    tong_ngay += so_ngay[i]
  tong_ngay += N

print(tong_ngay)