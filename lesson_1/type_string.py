from enum import unique

age = 18 #integer
price = 18.8 #float
name = 'Sveta' #string
is_name = True #bool

fruits = ['apple' , 'banana' , 'mango']
ages = [18 , 18 , 18]
person = {
    "name" : "Sveta",
    "age" : 18,
}

coordinates = (78.89, 51,81)
unique_numbers = {1,2,6,7,1,5}

print(type(age))
print(type(coordinates))
print(type(name))
print(type(unique_numbers))
print(type(person))
print(unique_numbers)
#======================

s1 = 'Victor'
s2 = "I want to say\"hello\""
print(s1 + s2)
S3 ="First str\nSecond str \nThird str"
print(S3)

first_name = "Sveta"
last_name ="Svetlaya"
full_name = first_name + " " + last_name
print(full_name)

long_str = "Mama "*5
print(long_str)

city = "New York"
temperature = 27
text = f"Today in {city} the temperature is {temperature} degress."
print(text)

word = "Privet"
print(word[0])
print(word[3])
print(word[3:5])
print(word[3:])
print(word[:5])
print(word[1:len(word)])
print(word[1:6])
print(word[1:])
print(word[-1])
print(word[::-1])

text1 = " I like walking "
text2 = "i love walking "
print(text1)
print(text2)
print(text1.lower())
print(text1.title())
print(text2.title())
print(text2.capitalize())

print(text1.strip())
print(text1.lstrip())
print(text1.rstrip())

print(text1.strip().replace('walking','hiking'))

parts = text2.split(' ')
print(parts)
print(" ,".join(parts))
print(text2.find('walking'))
print("abracadabra". count('a'))
print("abracadabra".index('a'))
print("345678".isdigit())
print("345678b".isdigit())
print("BhgsaY3". isalpha())

# 16.12.2026 --> "Year: 2026, month: 12, day: 16"
date = "16.12.2026"
parts = date.split(".")
day = parts[0]
month = parts[1]
year = parts[2]

print(f"Year: {year}, month: {month}, day: {day}")

text4 = "My name is {} and I'm {} years old".format("Sveta",13)
print(text4)










