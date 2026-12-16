fruits = ["apple", "banana", "cherry", "cherry"]
print(fruits)
numbers = [1,2,3,4,5,2]
print(numbers)
mix = ["apple","banana","cherry","cherry", 1, 2, 3, True, False, 56.9]
print(mix)
empty=[]
print(empty)
print("Length mix:", len(mix))
print(mix[4])
print((mix)[-1])
print(mix[-2])
print(mix[::-1])

mix[1] = "cherry"
print(mix)
mix.append("banana")
print(mix)
mix.insert(2,"banana")
print(mix)
mix.remove("banana")
print(mix)

degress = [109, 2, 34, 56, 90, 78, 0]
print(degress)
print(sorted(degress))
print(sorted(degress, reverse=True))
print(min(degress), max(degress), sum(degress))
print(max(degress), min(degress), sum(degress))
print("56 in list?", 56 in degress)

for fruit in fruits:
    print("I have in my basket:", fruit)

for index, degree in enumerate(degress):
    print(f"{index}: {degree}")