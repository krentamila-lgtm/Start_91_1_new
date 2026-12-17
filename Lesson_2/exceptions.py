#====ZeroDivisionError: division by zero========
#print(10/0)
#print("Hello World")

#===ValueError: invalid literal for int() with base 10: 'two'
#age = int("two")
#print(age)

#====TypeError: can only concatenate str (not "int") to str
#res = "5"+5
 #======IndexError: list index out of range
 #names =["Sveta", "Anna"]
 #print(names[4])

 #======KeyError:`age`
#person = {"name: "Sveta}
#print(person["age"])

try:
    res =10/0
    print(res)
except ZeroDivisionError:
    print("Division by zero")
print("My program is working")

age1 = "22"
try:
    age_number = int(age)
    print("Ваш возвраст":,age_number)
except ValueError:
    print("Вы ввели не число! Введите цифры")
