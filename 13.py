n = int(input())
c = int(input())
r = int(input())
str = n * c
str2 = (r // str)
strok = (r - (str2 * str)) % n
stolb = (r - (str * str2)) // n + 1
print('страница', str2 + 1, 'столбец', stolb, 'строка', strok)