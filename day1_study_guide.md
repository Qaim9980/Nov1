# Day 1 Python Study Guide

## Table of Contents
1. [Python Basics](#python-basics)
2. [Variables and Data Types](#variables-and-data-types)
3. [Strings](#strings)
4. [Numbers and Operations](#numbers-and-operations)
5. [Data Structures](#data-structures)
6. [Control Flow](#control-flow)
7. [Functions](#functions)
8. [File Operations](#file-operations)
9. [Error Handling](#error-handling)
10. [Best Practices](#best-practices)

## Python Basics

### What is Python?
- High-level, interpreted programming language
- Easy to read and write (readable syntax)
- Cross-platform (Windows, Mac, Linux)
- Used for web development, data science, AI, automation

### Key Features
- **Interpreted**: No compilation needed
- **Dynamic typing**: Variables don't need type declaration
- **Indentation-based**: Uses spaces/tabs for code blocks
- **Case sensitive**: `Variable` and `variable` are different

## Variables and Data Types

### Variable Assignment
```python
name = "Alice"      # String
age = 25           # Integer
height = 5.6       # Float
is_student = True  # Boolean
```

### Basic Data Types
| Type | Description | Example |
|------|-------------|---------|
| `str` | Text/String | `"Hello"` |
| `int` | Integer | `42` |
| `float` | Decimal number | `3.14` |
| `bool` | True/False | `True` |

### Type Checking
```python
type(variable_name)  # Returns the type
isinstance(variable, type)  # Checks if variable is of specific type
```

## Strings

### String Creation
```python
single_quotes = 'Hello'
double_quotes = "World"
multiline = """This is a
multiline string"""
```

### String Operations
```python
# Concatenation
full_name = first_name + " " + last_name

# Formatting
f"My name is {name} and I am {age} years old"

# Common methods
text.upper()        # Convert to uppercase
text.lower()        # Convert to lowercase
text.title()        # Title case
text.strip()        # Remove whitespace
text.replace(old, new)  # Replace text
len(text)          # Get length
```

### String Indexing and Slicing
```python
word = "Python"
word[0]     # First character: 'P'
word[-1]    # Last character: 'n'
word[0:3]   # First 3 characters: 'Pyt'
word[2:]    # From index 2 to end: 'thon'
```

## Numbers and Operations

### Arithmetic Operators
| Operator | Description | Example |
|----------|-------------|---------|
| `+` | Addition | `5 + 3 = 8` |
| `-` | Subtraction | `5 - 3 = 2` |
| `*` | Multiplication | `5 * 3 = 15` |
| `/` | Division | `5 / 3 = 1.67` |
| `//` | Floor Division | `5 // 3 = 1` |
| `%` | Modulus | `5 % 3 = 2` |
| `**` | Exponentiation | `5 ** 3 = 125` |

### Comparison Operators
| Operator | Description |
|----------|-------------|
| `==` | Equal to |
| `!=` | Not equal to |
| `<` | Less than |
| `>` | Greater than |
| `<=` | Less than or equal |
| `>=` | Greater than or equal |

## Data Structures

### Lists
```python
# Creation
fruits = ["apple", "banana", "orange"]

# Operations
fruits.append("grape")      # Add to end
fruits.insert(1, "mango")   # Insert at position
fruits.remove("banana")     # Remove by value
fruits.pop()               # Remove last item
fruits[0]                  # Access by index
len(fruits)                # Get length
```

### Tuples (Immutable)
```python
coordinates = (10, 20)
colors = ("red", "green", "blue")
# Cannot be modified after creation
```

### Dictionaries
```python
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A"
}

# Access and modify
student["name"]           # Get value
student["email"] = "..."  # Add new key
student.keys()           # Get all keys
student.values()         # Get all values
```

### Sets (Unique elements)
```python
numbers = {1, 2, 3, 4, 5}
numbers.add(6)           # Add element
numbers.remove(1)        # Remove element
```

## Control Flow

### Conditional Statements
```python
if condition:
    # Execute if condition is True
elif another_condition:
    # Execute if another_condition is True
else:
    # Execute if all conditions are False
```

### Loops

#### For Loop
```python
# Loop through range
for i in range(5):
    print(i)

# Loop through list
for item in my_list:
    print(item)
```

#### While Loop
```python
count = 0
while count < 5:
    print(count)
    count += 1
```

### Loop Control
- `break`: Exit the loop
- `continue`: Skip to next iteration

## Functions

### Function Definition
```python
def function_name(parameters):
    """Optional docstring"""
    # Function body
    return value  # Optional
```

### Examples
```python
def greet(name):
    return f"Hello, {name}!"

def add_numbers(a, b=0):  # Default parameter
    return a + b

# Function call
result = add_numbers(5, 3)
```

## File Operations

### Writing to File
```python
with open("filename.txt", "w") as file:
    file.write("Hello, World!")
```

### Reading from File
```python
with open("filename.txt", "r") as file:
    content = file.read()
```

## Error Handling

### Try-Except Block
```python
try:
    # Code that might cause an error
    result = 10 / 0
except ZeroDivisionError:
    # Handle specific error
    print("Cannot divide by zero")
except Exception as e:
    # Handle any other error
    print(f"An error occurred: {e}")
```

## Best Practices

### Naming Conventions
- Variables and functions: `snake_case`
- Constants: `UPPER_CASE`
- Classes: `PascalCase`

### Code Style
- Use 4 spaces for indentation
- Keep lines under 80 characters
- Use meaningful variable names
- Add comments for complex logic
- Use docstrings for functions

### Common Patterns

#### List Comprehension
```python
# Instead of:
squares = []
for i in range(10):
    squares.append(i**2)

# Use:
squares = [i**2 for i in range(10)]
```

#### String Formatting
```python
# Preferred (f-strings)
name = "Alice"
age = 25
message = f"My name is {name} and I am {age} years old"
```

## Quick Reference

### Built-in Functions
- `print()`: Output to console
- `input()`: Get user input
- `len()`: Get length
- `type()`: Get data type
- `range()`: Generate number sequence
- `int()`, `float()`, `str()`: Type conversion

### Useful Methods
- String: `.upper()`, `.lower()`, `.strip()`, `.split()`, `.join()`
- List: `.append()`, `.insert()`, `.remove()`, `.pop()`, `.sort()`
- Dictionary: `.keys()`, `.values()`, `.items()`, `.get()`

## Practice Tips

1. **Start Small**: Begin with simple programs
2. **Practice Daily**: Consistency is key
3. **Read Code**: Study other people's code
4. **Debug**: Learn to find and fix errors
5. **Build Projects**: Apply concepts in real projects
6. **Use Documentation**: Python.org has excellent docs
7. **Join Communities**: Stack Overflow, Reddit r/Python

## Next Steps for Day 2

- Object-Oriented Programming (Classes and Objects)
- Advanced data structures
- Regular expressions
- Working with external libraries
- File handling and CSV operations
- API interactions
- Database basics

Remember: Programming is learned by doing. Practice these concepts with your own examples!
