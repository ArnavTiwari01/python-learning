# tuples are used to store multiple values and items in single varaible 

# creating a tuple
mytuple = ("apple", "cherry", "mango")
print(mytuple)

# tuple items are ordered, unchangeable and can allow duplicate values 

# measing the lenght of the tuple
mytuple1 = ("apple", "mango")
print(len(mytuple1))

# creating a tuple with one item 
tuple2 = ("apple",)
print(type(tuple2))     # if we remove the ',' then it would be class <str> instead of tuple

# creating an empty tuple
tuple3 = ()
print(type(tuple3))

# a tuple can have any type of data stored in it 
tuple4 = ("apple", 1, True, 3j)
print(tuple4)

# Accessing tuples--
mytuple = ["hello", "world"]
print(mytuple[0])
print(mytuple[-1])
print(mytuple[0:1])

# updating tuples--
# once tuples are created its value can not be changed, if u wanna change it then first, convert it into a list and then edit 

# changing tuple values
x = ("hello", "python")
y = list(x)
y[1] = "java"
x = tuple(y)
print(x)

# adding items 
x = ("apple", "mango", "cherry")
y = list(x)
y[2] = "pear"
x = tuple(y)
print(x)

# adding a tuple to a tuple
x = ("apple", "mango")
y = ("cherry",)
x += y
print(x)

# removing items - u cant remove or upadte any tuple, but u can convert them into a list and then do it 
x = ("apple", "cherry", "mango")
# lest say if i want to remove cherry, we'll first convert it into a list and then we'll remove it 
y = list(x)
y.remove("cherry")
x = tuple(y)
print(x)
# made y, and converted x into a list to it, then removed cherry and then converted it back into a tuple and then excuted the code 

# del - we do not have to convert a tuple into a list in order to delete it fully
# del works in tuple, and it rmemoves the whole tupple

x = ("cherry", "mango")
del x 
# print(x)     # its showing error, because there is no x defined as it is already deleted 


# unpacking a tuple----
# When we create a tuple, we normally assign values to it. This is called "packing" a tuple:
cars = ("bmw", "merc", "def")
(good, big, average) = cars
print(good)
print(big)
print(average)

# Using Asterisk*
# If the number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list:

fruits = ("apple", "cherry", "mango", "peach", "litchy")
(tasty, *mid) = fruits
print(tasty)
print(mid)

# anterisk works selectively 
fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits

print(green)
print(tropic)
print(red)

# looping a tuple--
thistuple = ("apple", "cherry")
for x in thistuple:
    print(x)

# loop through index numbers 
thistuple = ("cherry", "mango", "apple")
for x in range(len(thistuple)):
    print(thistuple[x])

# using a while loop
thistuple = ("nmw", "merc", "audi")
i = 0
while i < len(thistuple):
    print(thistuple[i])
    i += 1 


# join tuples --
# To join two or more tuples you can use the + operator:

tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)

# multiply tuples
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)

# tuple methods---

# count()	Returns the number of times a specified value occurs in a tuple
# index()	Searches the tuple for a specified value and returns the position of where it was found
