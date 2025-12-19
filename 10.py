x, y = map(int, input().split())
a = max(0, (x % y))
b = max(0, (y % x))
print(1 - a * b)