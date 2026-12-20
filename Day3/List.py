# python support 4 type collection
# list
# tuple
# set
# Dictionary


# 1.List : List is collection which is ordered and changable.in python list are written with a square bracket []. List are mutable

# Accessing item from list
mynum = [10, 20, 30, 40, 50]  # index start from zero
print(mynum[0])
print(mynum[4])
print(mynum[-1])
print(mynum[-2])


# Ranges of indexes
fruitslist = ["Apple", "Banana", "Orange", "melon", "mango"]
print(fruitslist)
print(fruitslist[0:1])
print(fruitslist[2:3])
print(fruitslist[-3:-1])


# Changes in list value because list is mutable obejct we can alter or changes any values from inside list
fruit = ["apple", "orange", "watermelon", "peru"]
print(fruit)  # ["apple","orange","watermelon","peru"]

fruit[0] = "pineapple"  # this will change the value based on index
print(fruit)  # ['pineapple', 'orange', 'watermelon', 'peru']

# Read the list item using loop
studentname = ["Shivam", "rohan", "punit", "roshan", "santosh"]
for i in studentname:
    print(i)


# Example : Check if the item is exist in list or not
myfruitlist = ["apple", "orange", "banana", "watermelon"]

if "apple" in myfruitlist:
    print("Yes, apple is present in fruitlist")
else:
    print("No, apple is not present in mylist")

# Example : List lenght (counting the number of item in a list)

mylistdetails = ["house", "office", "palace"]
print(len(mylistdetails))


# Example : Add items in list there are two ways , one is append() and second is insert()

items = ["apple", "Banana", "Cherry"]
items.append("orange")
print(items)
items.insert(1, "Orange")  # Add item somewhere in little middle of list based on index
items.insert(3, "peru")
print(items)

# Remove item from the list
# with the help of pop() we can remove item from the list
vehiclelist = ["Car", "scooty", "bullet"]
vehiclelist.pop(0)  # here we should specify index not the value
print(vehiclelist)  # ['scooty', 'bullet']


# Other way to remove item from the list using del
# del
studentName = ["Rohan", "Sohan", "Amit"]
del studentName[0]  # here del command remove single item from the list based on index

print(studentName)  # ['Sohan', 'Amit']

# If you want to remove all the item from the list then use clear function
vovels = ["a", "e", "i", "o", "u"]
vovels.clear()
print(vovels)  # you will get empty list []


# Example Copy list of items into some other list
# 1.List()
mylist1 = ["lion", "ship", "elephant"]
mylist2 = list(mylist1)
print(mylist1)  # ['lion', 'ship', 'elephant']
print(mylist2)  # ['lion', 'ship', 'elephant']


# 2 copy()
list1 = ["1", "2", "3"]
list2 = list1.copy()
print(list1)  # ['1', '2', '3']
print(list2)  # ['1', '2', '3']

# Example: How to combined and join two list
# Way 1 using+operator

listdata1 = ["a", "b", "c"]
listdata2 = [1, 2, 3]
listdata3 = listdata1 + listdata2
print(listdata3)  # ['a', 'b', 'c', 1, 2, 3]


# Way 2 using looping statement join two list
data1 = ["p", "q", "r"]
data2 = [4, 5, 6]

for i in data2:
    data1.append(i)
    print(data1)  # ['p', 'q', 'r', 4, 5, 6]

# Way 3 Using extend function we can join the two list
list12 = ["q", "r", "s"]
lsit13 = [2, 3, 4]
list12.extend(lsit13)
print(list12)  # ['q', 'r', 's', 2, 3, 4]
