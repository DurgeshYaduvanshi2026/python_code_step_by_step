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

fruit[0] = "pineapple" # this will change the value based on index
print(fruit) # ['pineapple', 'orange', 'watermelon', 'peru']

#Read the list item using loop 
studentname=["Shivam","rohan","punit","roshan","santosh"]
for i in studentname:
    print(i)
