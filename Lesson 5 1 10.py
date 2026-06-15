#Задание 1 

"""print("Enter your age: ")
choice = int(input())
if choice < 18:
    print("You aren't an adult.")
elif choice <= 65:
    print("You are an able-bodied person.")
else:
    print("You are a pensioner.")"""

#Задание 2

"""print("Thing to buy: ")
th = float(input())
if th < 1000: 
    discount = 0 
    print("Скидка не предоставляется.")
elif th <= 5000:
    discount = 5
    print("Скидка 5%.")
else:
    discount = 10
    print("Скидка 10%.")
final_price = th * (1 - discount / 100)
print("Финальная цена:", final_price)"""

#Задание 3

"""num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")
if operation == "+":
    print(num1 + num2)
elif operation == "-":
    print(num1 - num2)
elif operation == "*":
    print(num1 * num2)
elif operation == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation.")"""

#Задание 4

"""choice = float(input("Enter a number: "))
if choice % 2 == 0 and (choice % 10 == 6 or choice % 10 == 2):
    print("True")
else: 
    print("False")"""
#Задание 5

"""password = input("Enter password: ")
password1 = "admin123"
if password == "admin123":
    print("Access granted.")
else:
    print("Access denied.")"""

#Задание 6 

"""coordinate = input("Введите координаты квадрата: ").upper()

if len(coordinate) == 2 and coordinate[0] in "ABCDEFGH" and coordinate[1] in "12345678":
    col = ord(coordinate[0]) - ord('A')
    row = int(coordinate[1])

    if (col + row) % 2 == 0:
        print("В данном квадрате обитает синий попугай.")
    else:
        print("В данном квадрате обитает зелёный попугай.")
else:
    print("Квадрат пустой.")"""

#Заданий 7 

"""n = int(input("Enter a number: "))
k = int(input("Enter a number: "))
if k != 0 and n % k == 0:
    print("Число n кратно k")
else:
    print("Не кратно")"""

#Задание 8

"""lvl = int(input("Enter your level: "))
if lvl < 5:
    print("Access denied")
elif lvl >= 5:
    print("Access granted, you can enter")
if lvl < 0: 
    print("Uncorrect value, please enter correct value")
health_check = int(input("Enter your health: "))
if health_check > 50:
    print("You are healthy, you can enter the mission!")
if health_check <= 50:
    print("Your health is low, be careful on the mission!")
elif health_check <= 20: 
    print("Access denied, your health is too low, you can't enter the mission")
if health_check > 100:
    print("Uncorrect value, please enter a number between 0 and 100")"""

#Задание 9

"""inventory = ["яблоко", "шариковая ручка", "ключ"]
door = input("Введите предмет, который хотите использовать для открытия двери: ")
if "ключ" in inventory:
    print("У вас есть ключ, вы можете открыть дверь.")
else:
    print("У вас нет ключа, вы не можете открыть дверь.")
if "фонарь" in inventory:
    print("У вас есть фонарь.")
else:
    print("У вас нет фонаря, слишком темно, чтобы пройти.")
if "ключ" in inventory and "фонарь" in inventory:
    print("У вас есть ключ и фонарь, вы можете пройти через дверь.")
elif "ключ" in inventory and "фонарь" not in inventory:
    print("У вас есть ключ, но нет фонаря, вы не можете пройти через дверь.")
elif "ключ" not in inventory and "фонарь" in inventory:
    print("У вас есть фонарь, но нет ключа, вы не можете пройти через дверь.")
else:
    print("У вас нет ни ключа, ни фонаря, вы не можете пройти через дверь.")"""    

#Задание 10

"""king = "Enemies are coming! Are the archers ready?"
warrior = "For the Alliance!"
magician = "The spell is ready."
if king[-1] == '!' or king[-1] == '?':
    print("The king is ready for battle.")
else:
    print("The king is not ready for battle.")
if warrior [-1] == '!' or warrior[-1] == '?':
    print("The warrior is ready for battle.")
else:
    print("The warrior is not ready for battle.")
if magician[-1] == '!' or magician[-1] == '?':
    print("The magician is ready for battle.")
else: 
    print("The magician is not ready for battle.")"""
