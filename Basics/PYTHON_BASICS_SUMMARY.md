# Python Basics Study Summary

## 1. Basic Program and Comments

A Python program is executed line by line. `print()` displays output, while comments explain code.

```python
# This is a comment
print("Hello, World!")
```

- Use `#` for a single-line comment.
- Code readability and comments are important for learning and maintenance.

## 2. Variables and Data Types

A variable stores a value and does not need an explicit type declaration.

```python
name = "Varun Lad"
age = 27
marks = 95.5
is_active = True
```

Common basic data types:

| Type | Name | Example |
|---|---|---|
| `str` | String | `"Python"` |
| `int` | Integer | `27` |
| `float` | Decimal number | `95.5` |
| `bool` | Boolean | `True` / `False` |
| `list` | Ordered, changeable collection | `[1, 2, 3]` |
| `tuple` | Ordered, unchangeable collection | `(1, 2, 3)` |
| `set` | Unordered collection of unique values | `{1, 2, 3}` |
| `dict` | Key-value pairs | `{"name": "Alice", "age": 30}` |

Use `type(value)` to inspect a value's data type.

## 3. User Input

`input()` reads text entered by the user. Input is always returned as a string, so conversion may be necessary.

```python
name = input("Please enter your name: ")
print("Hello, " + name)

age = int(input("Enter your age: "))
```

Common conversions:

- `int("20")` converts text to an integer.
- `float("10.5")` converts text to a decimal number.
- `str(20)` converts a value to text.

## 4. Operators

### Arithmetic Operators

```python
print(9 + 3)  # Addition
print(9 - 3)  # Subtraction
print(9 * 3)  # Multiplication
print(9 / 3)  # Division
print(9 % 3)  # Remainder
print(9 ** 3) # Exponent
print(9 // 3) # Floor division
```

### Assignment Operators

```python
x = 10
x += 5  # x = x + 5
x -= 2  # x = x - 2
x *= 3  # x = x * 3
```

### Comparison Operators

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Comparison expressions produce a Boolean result:

```python
x = 10
print(x < 20)  # True
```

### Logical Operators

- `and`: true only if both conditions are true.
- `or`: true if at least one condition is true.
- `not`: reverses a Boolean value.

```python
a = 5
b = 10
print(a < b and b > 0)
print(a > b or b > 0)
print(not a > b)
```

## 5. Control Statements

### if Statement

```python
age = 18

if age >= 18:
    print("You are eligible to vote.")
```

### if-else Statement

```python
age = 16

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")
```

### if-elif-else Statement

```python
marks = 60

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
else:
    print("Grade C")
```

Python executes the first matching condition and then skips the remaining branches.

### Match Statement

The `match` statement compares a value against multiple cases.

```python
http_code = 300

match http_code:
    case 100:
        print("Information")
    case 200:
        print("Success")
    case 300:
        print("Redirection")
    case _:
        print("Unknown status")
```

`case _` is the default case.

## 6. Loops

Loops repeat a block of code.

### for Loop

Use a `for` loop to iterate over a sequence or collection.

```python
fruits = ["apple", "banana", "cherry"]

for fruit in fruits:
    print(fruit)
```

### while Loop

Use a `while` loop as long as a condition remains true.

```python
count = 0

while count <= 5:
    print(count)
    count += 1
```

Always ensure that a `while` loop has a valid path to eventually stop, to avoid an infinite loop.

Loop controls:

- `break` exits the loop.
- `continue` skips the current iteration.

## 7. Strings

Strings are sequences of characters enclosed in quotes.

```python
text = "Python"
print(text)
```

Useful operations:

```python
text = "Hello World"

print(text.lower())       # hello world
print(text.upper())       # HELLO WORLD
print(text.strip())       # Removes leading and trailing spaces
print(text.find("o"))     # First index of "o"
print(text.replace("World", "Python"))
print("Hello" + " " + "World")
```

### String Indexing

```python
text = "Python"

print(text[0])   # P
print(text[-1])  # n
```

### String Slicing

The syntax is `text[start:stop:step]`. The `stop` index is excluded.

```python
print(text[0:3])   # Pyt
print(text[2:])    # thon
print(text[:4])    # Pyth
print(text[::-1])  # nohtyP
```

## 8. Lists

Lists are ordered and mutable, meaning their values can be changed.

```python
items = ["apple", "banana", "cherry"]

print(items[0])
items.append("orange")
items.insert(1, "grape")
items.remove("banana")
print(items)
```

Common operations:

- `append(value)` adds a value to the end.
- `insert(index, value)` adds a value at an index.
- `remove(value)` removes the first matching value.
- `pop()` removes and returns the final item by default.
- `len(items)` returns the number of items.
- `items[index]` accesses an item.

## 9. Tuples

Tuples are ordered but immutable, so their values cannot be changed after creation.

```python
countries = ("India", "USA", "UK", "Australia", "India")

print(countries[2])
print(countries.count("India"))
print(countries.index("UK"))
```

Use a tuple when collection values should remain fixed.

## 10. Sets

Sets are unordered collections that store unique values.

```python
fruits = {"apple", "banana", "cherry"}

fruits.add("orange")
fruits.remove("banana")

for fruit in fruits:
    print(fruit)
```

Sets are useful for:

- Removing duplicate values.
- Membership testing.
- Set operations such as union and intersection.

## 11. Dictionaries

Dictionaries store values using unique keys.

```python
user = {"name": "Alice", "age": 30, "city": "New York"}

print(user["name"])
print(user.get("age"))

user["age"] = 31
user["country"] = "India"
print(user)
```

Common operations:

- `dictionary[key]` accesses or adds a value.
- `dictionary.get(key)` safely retrieves a value.
- `dictionary.keys()` gets all keys.
- `dictionary.values()` gets all values.
- `dictionary.items()` gets key-value pairs.
- `len(dictionary)` gets the number of entries.

## 12. Functions

A function is a reusable named block of code.

```python
def print_name(name):
    print("Hello, " + name)

print_name("Alice")
```

Functions can accept parameters and return values:

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

Important concepts:

- `def` defines a function.
- Parameters receive supplied values.
- `return` sends a result back to the caller.
- A function can be called multiple times.

## 13. File Handling

Use `open()` with a file mode, and a `with` block to manage the file safely.

### Write to a File

```python
with open("data.txt", "w") as file:
    file.write("Hello World")
```

### Read from a File

```python
with open("data.txt", "r") as file:
    content = file.read()
    print(content)
```

### Append to a File

```python
with open("data.txt", "a") as file:
    file.write("\nNew text")
```

Common modes:

- `"r"`: read.
- `"w"`: write; creates or overwrites the file.
- `"a"`: append; adds content to the end.

The `with` statement automatically closes the file.

## 14. Exceptions

Exceptions are runtime errors. `try` contains code that may fail, and `except` handles that failure.

```python
try:
    divisor = int(input("Enter a divisor: "))
    result = 100 / divisor
    print(result)
except ZeroDivisionError:
    print("Division by zero is not allowed.")
except ValueError:
    print("Please enter a valid integer.")
finally:
    print("Execution complete")
```

Exception parts:

- `try`: code that may raise an exception.
- `except`: handles a specific or general exception.
- `else`: runs only if no exception occurs.
- `finally`: runs whether or not an exception occurs.

### Custom Exceptions

Create a custom exception by inheriting from `Exception`.

```python
class UnderAgeError(Exception):
    pass

age = int(input("Enter your age: "))

if age < 18:
    raise UnderAgeError("Age must be 18 or greater")

print("Access granted")
```

A custom exception can represent a problem specific to an application's rules.

## 15. Object-Oriented Programming

OOP organizes code around objects, classes, attributes, and methods.

- A **class** is a blueprint.
- An **object** is an instance of a class.
- An **attribute** stores object data.
- A **method** is a function belonging to a class.

### Classes and Objects

```python
class Car:
    wheels = 4

    def display(self):
        print("This car has", self.wheels, "wheels")

my_car = Car()
my_car.display()
```

### Constructor

The `__init__` method initializes an object when it is created.

```python
class Car:
    def __init__(self, name, color):
        self.name = name
        self.color = color

my_car = Car("BMW", "Black")
print(my_car.name, my_car.color)
```

- `self` refers to the current object instance.
- `__init__` is the constructor.

### Encapsulation

Encapsulation keeps data and the methods that operate on it together while restricting direct access.

```python
class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
```

- A double underscore prefix (`__`) creates a conventionally private attribute.
- Getter and setter methods provide controlled access.

Encapsulation helps:

- Protect internal state.
- Validate changes.
- Hide implementation details.

### Inheritance

Inheritance allows a child class to reuse attributes and methods from a parent class.

```python
class Vehicle:
    def move(self):
        print("Vehicle moves")

class Car(Vehicle):
    def color(self):
        print("Car is black")

my_car = Car()
my_car.move()
my_car.color()
```

Inheritance creates an "is-a" relationship:

- A `Car` is a `Vehicle`.
- It promotes code reuse and organization.

One-to-many inheritance means one parent has multiple child classes.

```python
class Vehicle:
    pass

class Car(Vehicle):
    pass

class Bike(Vehicle):
    pass
```

Many-to-one inheritance describes multiple child classes inheriting from the same parent. Python also supports other inheritance patterns, including multiple inheritance.

### Polymorphism

Polymorphism means the same operation or method name can have different behavior for different classes.

```python
class Animal:
    def speak(self):
        print("Animal makes sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

class Cat(Animal):
    def speak(self):
        print("Cat meows")

animals = [Dog(), Cat()]

for animal in animals:
    animal.speak()
```

- Method overriding occurs when a child class redefines a parent method.
- Polymorphism lets code operate on objects through a common interface.

## 16. Important OOP Terminology

- **Abstraction**: expose essential behavior while hiding implementation details.
- **Inheritance**: reuse behavior from another class.
- **Encapsulation**: group data and operations and control access.
- **Polymorphism**: use the same interface with different implementations.
- **Instance**: a specific object created from a class.
- **Method overriding**: replace a parent method's behavior in a child class.
- **Public attribute**: normally accessible directly.
- **Private attribute**: intended to be restricted from direct external access.

## Study Checklist

- [ ] Declare variables and identify basic data types.
- [ ] Read and convert user input.
- [ ] Use arithmetic, assignment, comparison, and logical operators.
- [ ] Use `if`, `elif`, `else`, and `match` statements.
- [ ] Use `for` and `while` loops.
- [ ] Manipulate strings and use slicing.
- [ ] Add, remove, and access list items.
- [ ] Distinguish lists, tuples, sets, and dictionaries.
- [ ] Create functions with parameters and return values.
- [ ] Read, write, and append files.
- [ ] Handle exceptions with `try`, `except`, `else`, and `finally`.
- [ ] Create custom exceptions.
- [ ] Create classes, objects, attributes, and methods.
- [ ] Use constructors and `self` correctly.
- [ ] Implement encapsulation with controlled access.
- [ ] Implement inheritance and method reuse.
- [ ] Demonstrate polymorphism and method overriding.

## Recommended Next Topics

After completing these basics, continue with:

1. Modules and packages.
2. Built-in functions and useful standard-library modules.
3. Comprehensions for lists, dictionaries, and sets.
4. Lambda functions.
5. `*args` and `**kwargs`.
6. Multiple and multilevel inheritance.
7. Static methods and class methods.
8. Property decorators and getters/setters.
9. Context managers.
10. Small projects combining all of these concepts.
