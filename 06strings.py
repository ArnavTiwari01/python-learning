# Strings in python are surrounded by either single quotation marks, or double quotation marks.
# You can display a string literal with the print() function:

# Py string------

print("hello world")
a = "Im Arnav Tiwari"
print(a)

# Strings as Arrays, Square brackets can be used to access elements of the string.
b = "im a good person"
print(b[1])

# String Lenght 
c = "im in 12th grade"
print(len(a))

# Check string
txt = "the best things in life are free"
print("free" in txt)            # if the word is present in the variable it will print True and if not then it will print False.

# Check "if not" in string
txt2 = "im the best programmer in this whole world"
print("expensive" not in txt2)  # the result will be true because, its checking if expensive is not there in the text, and its not there so its giving us true value.

# Slicing strings--------

x = "hello world"
print(x[3:6])   #  3, 4, 5 (the last digit is not counted here)

y = "hello mom!"
print(y[:5])    # from starting postion to the end position

z = "hello world"
print(z[2:])    # from 2nd postion to the last position

# Negative indexing
f = "my fellow teamates are really hardworking!"
print(f[-7:-5])     # 0 is not counted while counting in negative indexing 

# Modify Strings---------
var1 = "my name is arnav"
print(var1.upper())

var2 = "MY NAME IS ARNAV"
print(var2.lower())

# Strip
func1 = "        HELLO.     INDIA.        "
print(func1.strip())            # removes whitespace, from starting and ending positions only but not from the middle 

func2 = "XXXHELLOXXX WORLDYYYYY"
print(func2.strip("XY"))        # removes the alphabet "X" and "Y" from startina and end postions but not from the middle. 

# in order to strip whitespaces from a particular side, we can use "l.strip()" or "r.strip()" l, r = left and right. 

# replace string
gov1 = "hello sir"
print(gov1.replace("sir", "mam"))   

gov2 = "hello world im arnav tiwari"
print(gov2.split())

# concentrate string
str = "hello"
str2 = "world"

print(str + str2) 
# helloworld

age = 17
print(f"my age is {age}")
