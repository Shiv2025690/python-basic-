#<---------------------- Dictionary ---------------------->

''' Dictionary=> it is a data structure in which we represent a group of object as key-value pair.

    Syntax=> dict_name={key:value}
    
    ->Indexing and Slicing is not allowed.
    ->Insertion order of item is preserved.
    ->Different types of data is allowed.
    ->Key must be unique but duplicates values are allowed.
    ->Mutable is nature.'''

#<------------ Practical ------------>

var={"Name":"Ankit","Age":28,"Address":"Lajpat Nagar",'Rank':12,'Username':'ankit123'}
print(type(var))
print(var)

#Printing the values using keys:

print(var['Name'],var['Age'])

#get()-> it is an another way to print the values using the keys:

print(var.get('Age','Not Applicable')) # single and double arguments can be given.
            # In the above example if age is not a key in the dict. then not applicable will be printed.

#pop()-> used to delete a value using key in which the whole key with value will be deleted.

print(var.pop('Rank'))

#keys()-> is used to find out the keys in the dictionary.

print(var.keys())

#values()-> is used to find out the values in the dictionary.

print(var.values())

#items()-> is used to print the keys and items in a () and each key and value is separated with comma (,).

print(var.items())

#The below method can be used to print the keys with values in separate line:

for key, values in var.items():
    print(key,values,sep=" : ") #here any symbol can be used in the sep=""

#mutation using keys:
var['Age']=50
print(var)

#clear()-> is used to delete the keys and items in the dictionary.

print(var.clear()) #None will be printed.
print(var) #{} will be printed.

#<-------------- Dictionary Complete -------------->