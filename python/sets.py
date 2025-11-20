#<---------------- Sets ---------------->

''' Set=> It is a data structure which is also called collection of different types of items, 
    in which we can represent a group of unique value as a single entity.

    ->symbol= {}
    
    Syntax=> set_name={item1,item2, ......, itemn}
    
    ->Insertion order is not preserved=> items can be inserted but the order is not specified.
    ->Duplication is not allowed: duplicate value can be written but in output only one item of same value will print.
    ->indext and slicing are not allowed.
    ->Order of items in output is different whenever we print the set.'''

#<---------- Practical ---------->

var={10,2.52,12,'aniket',True, False,13.258}
print(type(var))
print(var)

#add()-> used to add an item in the set.

var.add('sets')
print(var)

#update()-> used to add more than one item in the set.

var.update(["sets","Sets"])
print(var)

#pop()-> used to remove the last item in the set.

print(var.pop())
print(var)

#remove()-> used to remove any item that we want to remove from the set.

var.remove(12) #it will remove 12 from the set stored in 'var'.
print(var)

#union()-> this function prints the unique items of the two sets.

var1={12,25,2.32,'aniket',False,True,'ankush'}
u=var.union(var1) #other way to write union -> print(var | var1).
print(u)

#intersection()-> this function prints the same items stored in two lists.

i=var.intersection(var1) #other way to write intersection -> print(var & var1).
print(i)

#difference()-> this function is used to print the distinct items of the first set when two sets are 
#               compared in single set.

d=var.difference(var1) #other way to write difference -> print(var - var1).
print(d)

#symmetric_difference()-> this function is used to print the distinct items in the two sets in a single set.
print("syd")
sd=var.symmetric_difference(var1)
print(sd)

#clear()-> it is used to remove all the items stored in the set.

print(var1)
var1.clear()
print(var1)

#<---------------- Sets Complete ---------------->