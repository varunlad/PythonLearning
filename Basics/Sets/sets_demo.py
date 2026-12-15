fruits = {"apple", "banana", "cherry"}
for fruit in fruits:
    print(fruit)
    
fruits.add("orange")
print(fruits)

fruits.add("banana")  # This will not add a duplicate
print(fruits)

fruits.remove("apple")
print(fruits)

for fruit in fruits:
    print(fruit)