sum1 = 100 + 50      # 150 (100 + 50)
sum2 = sum1 + 250    # 400 (150 + 250)
sum3 = sum2 + sum2   # 800 (400 + 400)

# Arithematic Operator:
'''
+	Addition	x + y	
-	Subtraction	x - y	
*	Multiplication	x * y	
/	Division	x / y	
%	Modulus	x % y	
**	Exponentiation	x ** y	
//	Floor division	x // y	

'''
x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)

# Assignment operator 
# Used to assign values to variables.
# (=, +=, -=, *=, /=, %=, //=, **=, etc.)

# Example 1
x = 10
x += 5      # same as x = x + 5
print(x)    # 15

# Example 2
y = 20
y *= 3      # same as y = y * 3
print(y)    # 60

# Ternary Operator 
# Ternary Operator (Conditional Expression)
# A one-line if-else.

# Example 1
age = 18
status = "Adult" if age >= 18 else "Minor"
print(status)     # Adult

# Example 2
num = 7
result = "Even" if num % 2 == 0 else "Odd"
print(result)     # Odd

# Comparison (Relational) Operators
# Used to compare two values. Result is always True or False.
# (==, !=, >, <, >=, <=)

# Example 1
a = 10
b = 20
print(a > b)      # False
print(a != b)     # True

# Example 2
x = 15
y = 15
print(x == y)     # True
print(x <= y)     # True

# Logical Operators
# Used to combine conditions.
# (and, or, not)

# Example 1
age = 20
has_id = True
print(age >= 18 and has_id)     # True

# Example 2
marks = 35
print(marks >= 40 or marks == 35)   # True
print(not (marks >= 40))            # True


# Identity Operators
# Checks if two variables point to the same object in memory.
# (is, is not)

# Example 1
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)       # True  (same object)
print(a is c)       # False (different objects)

# Example 2
x = 10
y = 10
print(x is y)       # True (small integers are cached)
print(x is not y)   # False

# Membership Operators
# Checks if a value exists in a sequence (string, list, tuple, etc.).
# (in, not in)

# Example 1
fruits = ["apple", "banana", "mango"]
print("apple" in fruits)        # True
print("orange" not in fruits)   # True

# Example 2
name = "Arnav"
print("a" in name)              # True
print("z" not in name)          # True


# 7. Bitwise Operators
# Works on binary bits of numbers.
# (&, , ^, ~, <<, >>)

# Example 1
a = 5     # binary: 0101
b = 3     # binary: 0011

print(a & b)    # 1  (0101 & 0011 = 0001)
print(a | b)    # 7  (0101 | 0011 = 0111)

# Example 2
x = 8     # binary: 1000
print(x << 1)   # 16 (1000 → 10000)
print(x >> 1)   # 4  (1000 → 0100)

