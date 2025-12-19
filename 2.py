a = int(input())
hours = a // (60*60)
min = (a - hours * 60 * 60) // 60
sec = (a - hours * 60 * 60 - min * 60)
print('Часы:', hours, 'Минуты:', min, 'Секунды:', sec)