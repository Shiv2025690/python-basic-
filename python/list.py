#<---------------- List ---------------->

''' Lists=> any type of data can be stored, duplication is allowed and are mutable in nature;
        ->symbol=[]

         Syntax-> a=[1,2,"ankit",4.5]
        
        ->Duplicates are allowed.
        ->Mutable in nature. '''

d=[2,23,4.5,23,"ankit",True,23]
print(type(d))
print(d)

print(d[1]) #printing the value of item stored at index 1.

d[3]=25 #changing the value of an item at index 3 in list "d".

d.insert(2,"Python") #inserting an item in list.

print(d)

print(d.index(23,1)) #indexing to find an item other than the first index.

print(d[1:4]) #slicing- it will print from index 1 to 3.

print(d.count(True)) #count()- is used to the number of times of an item stored in the list.

d.pop() #pop()-> is used to delete the last item until we give the position of element.
print(d)

#extend()-> is used to combine the other list with the previous list or any other list that we want.
list2=["ankush",False]
d.extend(list2)
print(d)

#append()-> add the item at the end.
list2.append("Ramakant")
print(list2)

#copy()-> used to copy the whole list.
list3=list2.copy()
print(list3)

#sort()-> used to arrange the list items in ascending order.
list4=[2,10,43,20,87,16]
list4.sort() #this function cannot sort different types of items stored in the list.
print(list4)
list4.sort(reverse=True) #for sorting the list in descending order.
print(list4)

#reverse-> used to reverse the order of the list.
list2.reverse() #it can reverse different types of data stored in the list.
print(list2)

#Nested List-> another list inside a list.
list5=[10,2,5,23,['Ankush',True]]
print(list5)

#List comprehension--> to print the string item of particular condition.
list6=['Rahul','Ramesh','Aniket','Bhupesh','Ankit']
a=[word for word in list6 if word.startswith("R")]
print(a)

#List unpacking: means to unpack the list items and print each item using a variable.
n1,n2,n3,n4,n5=list6
print(n1) #Rahul
print(n2) #Ramesh
print(n3) #Aniket
print(n4) #Bhupesh
print(n5) #Ankit

#<------- List Complete ------>