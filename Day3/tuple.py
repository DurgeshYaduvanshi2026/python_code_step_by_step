# A tupple is collection which is order and unchangeable
# In python tuple are written with a round bracket
# tuple is imutable
# tuple is imutable below things are not possible
# 1. We can not modify existing value
# 2. We can not append new value
# 3. We can not insert a new value
# 4. We can not remove a value

# Example 1:
# Creating tuple
mytuple = ("apple", "banana", "orange")
print(mytuple)


# Example 2: Access tuple item
tuple1 = ("q", "r", "s")
print(tuple1[1])  # here output is r because tuple start from index value 0

print(tuple1[-1])  # here it will return s last item from tuple


# Example 3 : Ranges of indexes
tuple2 = ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l")
print(tuple2[2:5])  # ('c', 'd', 'e')
print(tuple2[-4:-1])  # ('i', 'j', 'k')


# Example 4: Changing tuple item
# By default tuple does not allow to change the value because it is immutable
# But there is work around
# tuple --->list(modify)--->tuple

tuple4 = ("One", "Two", "Three", "Four")
print(tuple4)  # ('One', 'Two', 'Three', 'Four')
mylist = list(tuple4)
mylist[0] = "eno"
tuple4 = tuple(mylist)
print(tuple4)  # ('eno', 'Two', 'Three', 'Four')


# Example 5: Reading tuple item using loop
tuple5 = ("t1", "t2", "t3")
for i in tuple5:
    print(i)

# Example 6: check if item exists(searching for an item in tuple)
tuple6 = ("a", "b", "c", "d")
if "b" in tuple6:
    print("Yes, b is present in tuple6")
else:
    print("No, b is not present in tuple")  # Yes, b is present in tuple6
