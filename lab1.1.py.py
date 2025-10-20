name = input("Введите имя: ")

age = int(input("Введите возраст: "))

gpa = float(input("Введите средний балл: "))


print("Имя".ljust(20)+"Возраст".ljust(10)+"Средний балл".ljust(14))

print(name.ljust(20,'-')+str(age).ljust(10,'-')+f'{gpa:.2f}'.ljust(14,'-'))