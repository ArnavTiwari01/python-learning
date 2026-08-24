# Lists
# Lists are used to store multiple items in a single variable.

thislist = ["apple", "banana", "cherry"]
print(thislist)
print(thislist[-1])     # print the last element of the list 


# access list items -----
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])        # will print starting from 2nd element (3rd posn) to the 5th, wont count it tho 

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[:4])         # will print from first element to the 4th one (not inlcuding the 4th element)


# change list items ----
list2 = ["apple", "banana", "cherry"]
list2[0] = "life"
print(list2)


list2 = ["apple", "banana", "cherry", "mangoes", "bench"]
list2[2:4] = "python", "arnav"
print(list2)


# Python add list items ----

# append - To add an item to the end of the list, use the append() method:
listx = ["cherry", "mango", "apple"]
listx.append("kiwi")
print(listx)        # kiwi will be printed in the end of the list 

# inset - To insert a list item at a specified index, use the insert() method.
listy = ["python", "java", "html", "cpp"]
listy.insert(1, "php")
print(listy)        # java will be replaced by php

# extend - To append elements from another list to the current list, use the extend() method.
lista = ["jake", "maria"]
listb = ["ashutosh", "arnav"]

lista.extend(listb)
print(lista)            # list a is extended by the elements of list b getting added in it 

# Remove items from the list -----
list1 = ["apple", "cherry", "pancake"]
list1.remove("apple")
print(list1)
# if an element is occured only 1 time, and if we are using remove and that elements name then only one time that element would be removed, both elements wont be removed.

# The pop() method removes the specified index.
list3 = ["apple", "cherry", "pancake"]
list3.pop(1)
print(list3)

# delete
listxy = ["cherry", "chocolate", "carbon"]
del listxy[1]
print(listxy)
# delete can remove a word from the list 
# delete can delete an entire list too 

# clear
# The clear() method empties the list.
# The list still remains, but it has no content.

listab = ["hello", "world", "im", "learning"]
listab.clear()
print(listab)
# in clear, the list exists but it is empty, but in delete the whole list is deleted...

# Loop lists
thislist = ["apple", "cherry", "pineapple"]
for x in thislist:
    print(x)

# Loop Through the Index Numbers
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])

# Using a While Loop
thislist = ["apple", "banana", "cherry"]
i = 0 
while i < len(thislist):
   print(thislist[i])
   i = i + 1

# relatively a shorter way of using while loop and printing all the elements:
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]

# list comprehension-------------
fruits = ["apple", "cherry"]
newlist = []

for x in fruits:
   print(x)
   newlist.append(x)

print(newlist)

# ex2:
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)

# ex3: 
newlist = [x for x in fruits if x != "apple"]       # only accept items which are not apple

# ex4:
newlist = [x for x in range(10)]

# ex5:
newlist = [x.upper() for x in fruits]


# sort list----
thelist = [10, 30, 20, 11]
thelist.sort()
print(thelist)

thelist.sort(reverse = True)
print(thelist)


thelist.reverse()
print(thelist)

# copy list-----
new = ["apple", "cherry"]
old = new.copy()
print(old)

# using the list method:
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)

# Make a copy of a list with the : operator:
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)

# join lists---
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)

# Append list2 into list1:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

for x in list2:
  list1.append(x)

print(list1)

# Use the extend() method to add list2 at the end of list1:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

list1.extend(list2)
print(list1)


'''
Topics we have covered: 

append()	Adds an element at the end of the list
clear()	Removes all the elements from the list
copy()	Returns a copy of the list
count()	Returns the number of elements with the specified value
extend()	Add the elements of a list (or any iterable), to the end of the current list
index()	Returns the index of the first element with the specified value
insert()	Adds an element at the specified position
pop()	Removes the element at the specified position
remove()	Removes the item with the specified value
reverse()	Reverses the order of the list
sort()	Sorts the list

'''
