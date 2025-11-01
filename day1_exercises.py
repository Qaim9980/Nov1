"""
DAY 1 PYTHON EXERCISES
=====================

Practice exercises to reinforce the concepts learned in Day 1.
Try to solve each exercise before looking at the solution.
"""

print("DAY 1 PYTHON EXERCISES")
print("=" * 30)

# ============================================================================
# EXERCISE 1: VARIABLES AND DATA TYPES
# ============================================================================

print("\nEXERCISE 1: Variables and Data Types")
print("-" * 40)

# Create variables for a person's information
person_name = "John Doe"
person_age = 30
person_height = 5.9
is_employed = True

print(f"Name: {person_name} (Type: {type(person_name).__name__})")
print(f"Age: {person_age} (Type: {type(person_age).__name__})")
print(f"Height: {person_height} (Type: {type(person_height).__name__})")
print(f"Employed: {is_employed} (Type: {type(is_employed).__name__})")

# ============================================================================
# EXERCISE 2: STRING OPERATIONS
# ============================================================================

print("\nEXERCISE 2: String Operations")
print("-" * 30)

sentence = "python is awesome"
print(f"Original: {sentence}")
print(f"Capitalized: {sentence.capitalize()}")
print(f"Title case: {sentence.title()}")
print(f"Upper case: {sentence.upper()}")
print(f"Word count: {len(sentence.split())}")
print(f"Character count: {len(sentence)}")

# ============================================================================
# EXERCISE 3: LISTS
# ============================================================================

print("\nEXERCISE 3: Lists")
print("-" * 18)

# Create and manipulate a shopping list
shopping_list = ["milk", "bread", "eggs"]
print(f"Initial list: {shopping_list}")

shopping_list.append("butter")
shopping_list.insert(1, "cheese")
print(f"After additions: {shopping_list}")

removed_item = shopping_list.pop(2)
print(f"Removed '{removed_item}': {shopping_list}")

# ============================================================================
# EXERCISE 4: DICTIONARIES
# ============================================================================

print("\nEXERCISE 4: Dictionaries")
print("-" * 25)

# Create a student record
student_record = {
    "name": "Alice Smith",
    "student_id": "12345",
    "courses": ["Math", "Physics", "Chemistry"],
    "gpa": 3.8
}

print(f"Student: {student_record['name']}")
print(f"ID: {student_record['student_id']}")
print(f"Courses: {', '.join(student_record['courses'])}")
print(f"GPA: {student_record['gpa']}")

# ============================================================================
# EXERCISE 5: CONDITIONAL STATEMENTS
# ============================================================================

print("\nEXERCISE 5: Conditional Statements")
print("-" * 35)

def check_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

test_scores = [95, 87, 76, 65, 45]
for score in test_scores:
    grade = check_grade(score)
    print(f"Score: {score} -> Grade: {grade}")

# ============================================================================
# EXERCISE 6: LOOPS
# ============================================================================

print("\nEXERCISE 6: Loops")
print("-" * 17)

# Print multiplication table
number = 5
print(f"Multiplication table for {number}:")
for i in range(1, 11):
    result = number * i
    print(f"{number} x {i} = {result}")

# ============================================================================
# EXERCISE 7: FUNCTIONS
# ============================================================================

print("\nEXERCISE 7: Functions")
print("-" * 20)

def calculate_bmi(weight, height):
    """Calculate Body Mass Index"""
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def bmi_category(bmi):
    """Determine BMI category"""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

# Test the functions
weight = 70  # kg
height = 1.75  # meters
bmi = calculate_bmi(weight, height)
category = bmi_category(bmi)

print(f"Weight: {weight} kg, Height: {height} m")
print(f"BMI: {bmi}")
print(f"Category: {category}")

# ============================================================================
# EXERCISE 8: LIST COMPREHENSIONS
# ============================================================================

print("\nEXERCISE 8: List Comprehensions")
print("-" * 32)

# Create lists using comprehensions
numbers = list(range(1, 11))
squares = [x**2 for x in numbers]
even_numbers = [x for x in numbers if x % 2 == 0]
odd_squares = [x**2 for x in numbers if x % 2 == 1]

print(f"Numbers: {numbers}")
print(f"Squares: {squares}")
print(f"Even numbers: {even_numbers}")
print(f"Odd squares: {odd_squares}")

# ============================================================================
# CHALLENGE EXERCISES
# ============================================================================

print("\nCHALLENGE EXERCISES")
print("-" * 25)

# Challenge 1: Palindrome checker
def is_palindrome(text):
    """Check if a string is a palindrome"""
    text = text.lower().replace(" ", "")
    return text == text[::-1]

test_words = ["racecar", "hello", "A man a plan a canal Panama"]
for word in test_words:
    result = is_palindrome(word)
    print(f"'{word}' is palindrome: {result}")

# Challenge 2: Word frequency counter
def count_words(text):
    """Count frequency of each word in text"""
    words = text.lower().split()
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    return word_count

sample_text = "python is great python is fun python is powerful"
word_freq = count_words(sample_text)
print(f"\nWord frequencies in '{sample_text}':")
for word, count in word_freq.items():
    print(f"'{word}': {count}")

# Challenge 3: Simple number guessing game logic
def number_guessing_game():
    """Simple number guessing game logic"""
    import random
    secret_number = random.randint(1, 10)
    guesses = [3, 7, 5, 8]  # Simulated guesses
    
    print(f"\nNumber Guessing Game (1-10)")
    print(f"Secret number: {secret_number}")
    
    for i, guess in enumerate(guesses, 1):
        print(f"Guess {i}: {guess}", end=" -> ")
        if guess == secret_number:
            print("Correct! You win!")
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

number_guessing_game()

print("\n" + "=" * 50)
print("EXERCISES COMPLETED!")
print("=" * 50)
print("Great job! You've practiced all the Day 1 concepts.")
print("Keep practicing these exercises to strengthen your Python skills.")
