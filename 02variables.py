# variabls are container storing values for temporary
x = 5
y = "john"

print(x)
print(y)

# casting 
## if you want a change a data type of a variable it can be done through casting 

a = str(10)
b = bool(10)
c = float(10)
# by this method we changed the datatype of the following numbers into string, integear and float values 

print(a)
print(b)
print(c)

# we can also find the type of the variable that we are gonna print
m = "trump"
print(type(m))  #<str>

# these are some ways in which u shouldnt create a VAR
"""
2myvar = "John"
my-var = "John"
my var = "John"

"""

# we can assign multiple values to multiple varaibles are once 
p, q, r = 10, "python", 12.3
print(p, q, r)
print(type(p))
print(type(q))
print(type(r))

# we can also unpack a collection using and assign them to variables 
fruits = ["apple", "banana", "cherry"]
f, g, h = fruits
print(f, g, h)

var1 = "hello"
var2 = "world"
print(var1, var2)   # hello world
print(var1 + var2)  # helloworld
# we can add two variables only if they are of same data type 

num1 = 10
num2 = 20
print(num1+num2)    #30

# global variables are those varables who are created outside of a function
one = "awesome"

def myfunc():
    one = "good"
    print("python is", one)

myfunc()
print("python is", one)
