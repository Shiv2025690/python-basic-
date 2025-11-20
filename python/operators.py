#<---------------------- Operators ---------------------->

''' Operators=> Operators are nothing but symbols that are used to perform certain tasks.

    => Types of Operators:
        
        ->Arithmetic Operators (+,-,*,/,//,**)
        ->Relational Operators (<,<=,>,>=,==,!=)
        ->Logical Operators (and, or, not)
        ->Bitwise Operators (applicable for int and bool value only):
            (a) &  -> Bitwise and (if both 1)
            (b) |  -> Bitwise or (if one is 1 and other is 0)
            (c) ^  -> Bitwise XOR
            (d) ~  -> Bitwise complement
            (e) >> -> Bitwise shift right
            (f) << -> Bitwise shift left
            
        ->Assignment Operator (=)
        ->Special Operators 
            (a) Identity Operator (is,is not)
            (b) Membership Operator (in,not in)'''

#<------------ Practical ------------>

a=13
b=2

#(1) Arithmetic Operators:

print(a+b)
print(a-b)
print(a*b)
print(a/b) # this can give the fractional output
print(a//b) # this cannot give the fractional output
print(a**b) # (a)^b

#(2) Relational Operators-> this will provide as true if condition satisfied and false if condition is not satisfied

print(a<b)
print(a>b)
print(a<=b)
print(a>=b)
print(a==b)
print(a!=b)


#(3) Logical Operators-> It compares two conditions and then print the output accordingly.

print(a<b and a>b) #false-> because only one condition is true
print(a<b or a>b) #true-> because one condition is true
print(not(a<b and a>b)) #true-> because it is the complement of and function.
print(not(a<b or a>b)) #false-> because it is the complement of or function.

#(4) Bitwise Operators:
'''
    (a) Bitwise and: if both 1 then 1 else 0
     e.g:- c=5,d=6
        5--> 101
        6--> 110
            -----
        4--> 100
            -----
    '''

c=5
d=6
print(c&d)

'''
    (b) Bitwise or: if any 1 then 1 else 0
     e.g: 5,6
        5--> 101
        6--> 110
            -----
        7--> 111
            ----- 

    '''

print(c|d)

'''
    (c) Bitwise XOR: if both 1 then 0 else 1
     e.g: 5,6
        5--> 101
        6--> 110
            -----
        3--> 011
            -----    
    '''

print(c^d)

'''
    (d) Bitwise Complement: 
     e.g. ~5=> -5-1
    '''

print(~5)

'''
    (e) Bitwise shift right (bits will shift to right)
     e.g:15
        15--> 1111
        >>--> 0111=>7  
    '''

print(15>>1) #right shift one time and if any number more than one is given in place of one then number of times will be same

'''
    (f) Bitwise shift left (bits will shift to left)
     e.g: 15
        15--> 1111
        <<--> 11110=> 30
    '''

print(15<<1)

#(5) Assignment Operators: used to assign the value to a variable

var=10
print(var)

#(6) Special Operators:
'''
    (a) identity operator-> is, is not
     e.g: a=13, b=2
    '''
print("id of a : ", id(a))
print("id of b : ", id(b))
print(a is b) # means a is equal to b-> answer false because a and b are different 
print(a is not b) # means a is not equal to b-> answer true because a and b are different.

'''
    (b) membership operator-> in, not in
     '''

v="India is great"
print("great" in v) # print true if "great" is present in the variable 'var'
print("hello" not in v) # print true if "hello" is not present in variable 'v'

#<------------ Operators Completed ------------>