# ************************* Lesson 1: *************************
# Variables and Data Types

# A variable stores a value in memory
x = 10
name = "Danish"
pi = 3.142
is_hungry = True
nothing = None

print(x, name, pi, is_hungry, nothing)

# Checking the type of variables
print(type(x))
print(type(pi))
print(type(name))
print(type(is_hungry))
print(type(nothing))

# Type Conversion (Casting)
a = 15
b = int(a)
c = float(a)
d = str(a)

# String Formatting
name = "Danish"
age = 20
print(f"Hello, my name is {name} and I am {age} years old")

# Multiple Assignment
a, b, c = 1, 2, 3
a, b = b, a
print(a, b)

# ********************* Task 1 — Simple Calculator *********************
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)

if num2 != 0:
    print("Quotient:", num1 / num2)
else:
    print("Quotient: Division by zero is undefined.")


# ************************ Lesson 2 — Lists in Python *************************
# Lists are ordered, mutable collections of items.
fruits = ["apple", "banana", "mango", "grapes"]

print(fruits[0])
print(fruits[-1])
print(fruits[1:3])

# List Methods
fruits.append("mango")
fruits.insert(1, "orange")
print(fruits)
fruits.remove("banana")
print(fruits)

# Useful List Functions
numbers = [5, 2, 9, 1, 5, 6]
print(len(numbers), min(numbers), max(numbers), sum(numbers))
print(sorted(numbers))

# Loop through a list
for fruit in fruits:
    print(fruit)

# Task — Favorite Movies
movies = ["Inception", "The Matrix", "Interstellar", "The Dark Knight", "Pulp Fiction"]
movies.append("3 Idiots")
movies.remove("The Matrix")
print(movies)


# ************************ Lesson 3 — Dictionaries in Python *************************
student = {
    "name": "Danish",
    "age": 20,
    "grade": "A"
}

print(student.get("name"))
student["age"] = 21
student["hobby"] = "coding"
print(student)

for key, value in student.items():
    print(f"{key}: {value}")

# Nested Dictionary Example
students = {
    "101": {"name": "Danish", "age": 20},
    "102": {"name": "Jagdesh", "age": 22},
}
print(students["101"]["name"])

# Task — Word Meanings
word = {
    'aberration': 'a departure from what is normal',
    'lucid': 'expressed clearly',
}
word['serendipity'] = 'fortunate discovery'
word.pop('lucid')
print(word)


# ************************ Lesson 4 — Tuples and Sets *************************
# Tuples are immutable lists.
fruits = ("apple", "banana", "cherry")
print(fruits[0], fruits[-1])

# Sets — unordered unique collections
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))
print("Difference:", set1.difference(set2))


# ************************ Loops in Python *************************
# For Loop
for i in range(5):
    print(i)

# While Loop
count = 0
while count < 5:
    print(count)
    count += 1

# Factorial Example
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial:", fact)

# Reverse a List using Loop
num_list = [12, 34, 56, 16, 89, 67, 43]
reverse_list = []
for i in range(len(num_list) - 1, -1, -1):
    reverse_list.append(num_list[i])
print(reverse_list)


# ************************ File Handling *************************
with open("myfile.txt", "w") as writeFile:
    writeFile.write("Hello from Python!\n")

with open("myfile.txt", "r") as readFile:
    data = readFile.read()
    print(data)


# ************************ OOP in Python *************************
# Product class represents a basic product
class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def display_info(self):
        print(f"Product name: {self.name}")
        print(f"Product price: {self.price}")
        print(f"Product category: {self.category}")


# Electronic inherits Product and adds warranty info
class Electronic(Product):
    def __init__(self, name, price, category, warranty_years):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years

    def display_info(self):
        super().display_info()
        print(f"Warranty: {self.warranty_years} years")


# Clothing inherits Product and adds size info
class Clothing(Product):
    def __init__(self, name, price, category, size):
        super().__init__(name, price, category)
        self.size = size

    def display_info(self):
        super().display_info()
        print(f"Size: {self.size}")


# Creating objects
electronic_product = Electronic("Refrigerator", 1200000, "Electronic", 15)
clothing_product = Clothing("Three Piece Suit", 12999, "Clothing", "Medium")

# Display info
electronic_product.display_info()
clothing_product.display_info()
