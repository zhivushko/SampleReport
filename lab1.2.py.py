# инициализируем пи и функцию синуса из базовой библиотеки
from math import pi, sin

#вывод заголовка таблицы
print("X (grad)".ljust(10) + "Y = sin(x)".ljust(16))
print(" "*26)
# просчитывание синуса на
for x in range(0,181,15):
    rad = x*pi/180
    y = sin(rad)
    print(str(x).ljust(10) + f'{y:.5f}'.ljust(16))