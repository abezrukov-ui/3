x, y, t = map(int, input().split())
z = (y * t)//100
print(x * t + z, 'Руб.', (y * t) % 100)