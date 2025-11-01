"""
DAY 1 PYTHON LECTURE - COMPLETE FUNDAMENTALS
===========================================

This lecture covers all essential Python concepts for beginners.
Run each section step by step to understand the concepts.
"""

# ============================================================================
# 1. INTRODUCTION TO PYTHON
# ============================================================================

print("=" * 50)
print("WELCOME TO PYTHON - DAY 1")
print("=" * 50)

# What is Python?
# - High-level programming language
# - Easy to read and write
# - Interpreted language (no compilation needed)
# - Used for web development, data science, AI, automation

# ============================================================================
# 2. BASIC SYNTAX AND STRUCTURE
# ============================================================================

print("\n2. BASIC SYNTAX")
print("-" * 20)

# Python uses indentation (spaces/tabs) instead of braces {}
# Comments start with #
# Case sensitive language

# ============================================================================
# 3. VARIABLES AND DATA TYPES
# ============================================================================

print("\n3. VARIABLES AND DATA TYPES")
print("-" * 30)

# Variables - containers to store data
name = "Alice"          # String
age = 25               # Integer
height = 5.6           # Float
is_student = True      # Boolean

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}")
print(f"Is Student: {is_student}")

# Check data types
print(f"Type of name: {type(name)}")
print(f"Type of age: {type(age)}")
print(f"Type of height: {type(height)}")
print(f"Type of is_student: {type(is_student)}")

# ============================================================================
# 4. STRINGS
# ============================================================================

print("\n4. STRINGS")
print("-" * 15)

# String creation
single_quote = 'Hello'
double_quote = "World"
multiline = """This is a
multiline string"""

print(single_quote)
print(double_quote)
print(multiline)

# String operations
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name  # Concatenation
print(f"Full name: {full_name}")

# String methods
text = "python programming"
print(f"Original: {text}")
print(f"Upper: {text.upper()}")
print(f"Title: {text.title()}")
print(f"Length: {len(text)}")
print(f"Replace: {text.replace('python', 'Python')}")

# String indexing and slicing
word = "Python"
print(f"First character: {word[0]}")
print(f"Last character: {word[-1]}")
print(f"First 3 characters: {word[:3]}")
print(f"Last 3 characters: {word[-3:]}")

# ============================================================================
# 5. NUMBERS AND ARITHMETIC OPERATIONS
# ============================================================================

print("\n5. NUMBERS AND ARITHMETIC")
print("-" * 25)

# Basic arithmetic
a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

# ============================================================================
# 6. INPUT AND OUTPUT
# ============================================================================

print("\n6. INPUT AND OUTPUT")
print("-" * 20)

# Output with print()
print("Hello, World!")
print("Name:", name, "Age:", age)
print(f"Formatted: My name is {name} and I am {age} years old")

# Input from user (commented out for demo)
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))
# print(f"Hello {user_name}, you are {user_age} years old")

# ============================================================================
# 7. LISTS
# ============================================================================

print("\n7. LISTS")
print("-" * 10)

# List creation
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = ["hello", 42, True, 3.14]

print(f"Fruits: {fruits}")
print(f"Numbers: {numbers}")
print(f"Mixed: {mixed}")

# List operations
fruits.append("grape")          # Add to end
fruits.insert(1, "mango")       # Insert at position
print(f"After adding: {fruits}")

removed = fruits.pop()          # Remove last item
print(f"Removed: {removed}")
print(f"After removing: {fruits}")

# List indexing and slicing
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"First 2 fruits: {fruits[:2]}")

# List methods
print(f"Length: {len(fruits)}")
print(f"Index of 'banana': {fruits.index('banana')}")

# ============================================================================
# 8. TUPLES
# ============================================================================

print("\n8. TUPLES")
print("-" * 12)

# Tuples are immutable (cannot be changed)
coordinates = (10, 20)
colors = ("red", "green", "blue")

print(f"Coordinates: {coordinates}")
print(f"Colors: {colors}")
print(f"First coordinate: {coordinates[0]}")
print(f"Number of colors: {len(colors)}")

# ============================================================================
# 9. DICTIONARIES
# ============================================================================

print("\n9. DICTIONARIES")
print("-" * 17)

# Key-value pairs
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A",
    "subjects": ["Math", "Science"]
}

print(f"Student: {student}")
print(f"Name: {student['name']}")
print(f"Age: {student['age']}")

# Dictionary operations
student["email"] = "alice@email.com"  # Add new key
student["age"] = 21                   # Update existing key
print(f"Updated student: {student}")

# Dictionary methods
print(f"Keys: {list(student.keys())}")
print(f"Values: {list(student.values())}")

# ============================================================================
# 10. SETS
# ============================================================================

print("\n10. SETS")
print("-" * 10)

# Sets contain unique elements
numbers_set = {1, 2, 3, 4, 5}
fruits_set = {"apple", "banana", "apple"}  # Duplicate removed

print(f"Numbers set: {numbers_set}")
print(f"Fruits set: {fruits_set}")

# Set operations
numbers_set.add(6)
numbers_set.remove(1)
print(f"Modified set: {numbers_set}")

# ============================================================================
# 11. BOOLEAN AND LOGICAL OPERATIONS
# ============================================================================

print("\n11. BOOLEAN AND LOGICAL OPERATIONS")
print("-" * 35)

# Boolean values
is_sunny = True
is_raining = False

print(f"Is sunny: {is_sunny}")
print(f"Is raining: {is_raining}")

# Logical operators
print(f"AND: {is_sunny and is_raining}")
print(f"OR: {is_sunny or is_raining}")
print(f"NOT sunny: {not is_sunny}")

# Comparison operators
x = 5
y = 10

print(f"{x} == {y}: {x == y}")
print(f"{x} != {y}: {x != y}")
print(f"{x} < {y}: {x < y}")
print(f"{x} > {y}: {x > y}")
print(f"{x} <= {y}: {x <= y}")
print(f"{x} >= {y}: {x >= y}")

# ============================================================================
# 12. CONDITIONAL STATEMENTS (IF/ELIF/ELSE)
# ============================================================================

print("\n12. CONDITIONAL STATEMENTS")
print("-" * 25)

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# ============================================================================
# 13. LOOPS
# ============================================================================

print("\n13. LOOPS")
print("-" * 12)

# For loop with range
print("Counting 1 to 5:")
for i in range(1, 6):
    print(f"Count: {i}")

# For loop with list
print("\nFruits:")
for fruit in ["apple", "banana", "orange"]:
    print(f"- {fruit}")

# While loop
print("\nCountdown:")
count = 5
while count > 0:
    print(f"T-minus {count}")
    count -= 1
print("Blast off!")

# ============================================================================
# 14. FUNCTIONS
# ============================================================================

print("\n14. FUNCTIONS")
print("-" * 15)

# Function definition
def greet(name):
    """This function greets a person"""
    return f"Hello, {name}!"

def add_numbers(a, b):
    """Add two numbers and return the result"""
    return a + b

def calculate_area(length, width=1):
    """Calculate area with default width"""
    return length * width

# Function calls
message = greet("Python")
print(message)

result = add_numbers(5, 3)
print(f"5 + 3 = {result}")

area1 = calculate_area(10, 5)
area2 = calculate_area(10)  # Uses default width
print(f"Area 1: {area1}, Area 2: {area2}")

# ============================================================================
# 15. ERROR HANDLING
# ============================================================================

print("\n15. ERROR HANDLING")
print("-" * 20)

# Try-except block
try:
    number = int("abc")  # This will cause an error
except ValueError:
    print("Error: Cannot convert 'abc' to integer")

try:
    result = 10 / 0  # Division by zero
except ZeroDivisionError:
    print("Error: Cannot divide by zero")

# ============================================================================
# 16. FILE OPERATIONS
# ============================================================================

print("\n16. FILE OPERATIONS")
print("-" * 20)

# Writing to a file
with open("sample.txt", "w") as file:
    file.write("Hello, Python!\n")
    file.write("This is Day 1 lecture.\n")

# Reading from a file
with open("sample.txt", "r") as file:
    content = file.read()
    print("File content:")
    print(content)

# ============================================================================
# 17. MODULES AND IMPORTS
# ============================================================================

print("\n17. MODULES AND IMPORTS")
print("-" * 25)

import math
import random
from datetime import datetime

# Using imported modules
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Random number: {random.randint(1, 10)}")
print(f"Current time: {datetime.now()}")

# ============================================================================
# 18. LIST COMPREHENSIONS
# ============================================================================

print("\n18. LIST COMPREHENSIONS")
print("-" * 25)

# Traditional way
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(f"Squares (traditional): {squares}")

# List comprehension way
squares_comp = [i ** 2 for i in range(1, 6)]
print(f"Squares (comprehension): {squares_comp}")

# With condition
even_squares = [i ** 2 for i in range(1, 11) if i % 2 == 0]
print(f"Even squares: {even_squares}")

# ============================================================================
# 19. PRACTICAL EXAMPLES
# ============================================================================

print("\n19. PRACTICAL EXAMPLES")
print("-" * 25)

# Example 1: Simple calculator
def calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b if b != 0 else "Cannot divide by zero"

print(f"Calculator: 10 + 5 = {calculator(10, 5, '+')}")

# Example 2: Count vowels in a string
def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

text = "Hello World"
print(f"Vowels in '{text}': {count_vowels(text)}")

# Example 3: Find maximum in a list
def find_max(numbers):
    if not numbers:
        return None
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

nums = [3, 7, 2, 9, 1]
print(f"Maximum in {nums}: {find_max(nums)}")

# ============================================================================
# 20. SUMMARY AND NEXT STEPS
# ============================================================================

print("\n" + "=" * 50)
print("DAY 1 SUMMARY")
print("=" * 50)

concepts_learned = [
    "Python basics and syntax",
    "Variables and data types",
    "Strings and string operations",
    "Numbers and arithmetic",
    "Input and output",
    "Lists, tuples, dictionaries, sets",
    "Boolean and logical operations",
    "Conditional statements",
    "Loops (for and while)",
    "Functions",
    "Error handling",
    "File operations",
    "Modules and imports",
    "List comprehensions",
    "Practical examples"
]

print("Concepts covered today:")
for i, concept in enumerate(concepts_learned, 1):
    print(f"{i:2d}. {concept}")

print("\nNext steps for Day 2:")
print("- Object-Oriented Programming (Classes and Objects)")
print("- Advanced data structures")
print("- Regular expressions")
print("- Working with APIs")
print("- Database operations")

print("\nCongratulations! You've completed Day 1 of Python learning!")
