#<------------------ Tuples ------------------>

''' Tuple=> It is a data structure which is also called collection of items, in which we can 
    store any type of data.
    -> symbol=()

    Syntax=> tuple_name=(item1, item2, ......, itemn)

    -> Duplication is allowed.
    -> Mutation is not allowed.
    -> Deletion is also not allowed.'''

#<------ Practical ------->

var=(2,20,25,25,'aniket',True, False,2.358,'rahul')
print(type(var))
print(var)

print(var[3]) # printing the item of tuple using the index.

# finding the index of an item in the tuple.
l=var.index(2.358)
print(l)

#<---------------- Tuples Complete ---------------->