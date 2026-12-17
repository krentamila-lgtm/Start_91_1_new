#================tuple===================
from itertools import product

from lesson_1.type_string import person

point = (10, 20)
print(point)
print(type(point))
single = (10,)
print(single)





print(type(10))

print(point[0])
print(point[-1])
print(len(point))

#point[1]=2 нельзя, т.к. tuple неизменяемый
x, y = point
print(f"x = {x}, y = {y}")

def min_max(values):
    return min(values), max(values)

low, high = min_max([6,10, 0, 79])
print(f"min = {low}, max = {high}")

#=============dict================
person ={
    "name" : "Sveta",
    "age" : 22,
    "city": "Limassol"
}
empty_dict = {}

print(person)
print(len(person))
print(person["city"])
person["email"] = "sveta@gmail.com"
print(person)
#print(person["family"])

print (person.get("family"))
print (person.get("family", "key not found"))

person["email"] = "sveta!@gmail.com"
print(person)

del person["email"]
print(person)

print("name" in person)
print("email" in person)

dict_any_types = {
    "name" : "Sveta",
    "two" : 2,
    (0,1):"wdje",
}

dict_any_types[(True,False)] = True
print(dict_any_types)
dict_any_types[(False,True)] = False
print(dict_any_types)

prices = {"milk" : 3, "bread" : 4, "eggs" : 5}
for product in prices:
    print("product", product)

    for product, price in prices.items():
        print(f"product, {product}, price, {price}$)




    raw_numbers = [9, 0, 7, 3, 0, 5, 7, 2, 8]

    result = sorted(set(raw_numbers))

    print(result)



