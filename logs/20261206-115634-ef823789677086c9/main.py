def Max_Of_Two(a, b) -> int:
    return a if a > b else b
    pass


a, b = map(int, input().split())
print(Max_Of_Two(a, b))