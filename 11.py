n = float(input())
hour = int(n // 30)
minute = int((n - hour * 30) * 2)
print(hour, minute)