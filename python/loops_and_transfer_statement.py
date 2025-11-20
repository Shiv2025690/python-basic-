#<---------------------- Loops and Transfer Statements---------------------->

'''
    (A) Iterative Statements:
            ->for loop:
                =>Syntax:-> for var_name in range(start,end):
                                statement

            ->while loop:
                =>Syntax:-> while condition:
                                statement

    (B) Transfer Statements:
            ->break: used to break the statement and no statement next to it will be executed.
            ->continue: used to skip the statement and this is used in loops.
            ->pass: used to bypass the statement and it is a null operation.    
                            '''

#<------------ Practical ------------>

#for loop:

a=int(input("Enter a number: "))
for i in range(1,11): #loop will run from 1 to 10
    print(a*i) #print the table of variable 'a'

#while loop:

password="python"

input_password=input("Enter the password: ")

while password != input_password:
    print("Enter the correct password!")
    input_password=input("Enter the password: ")

else:
    print("Unlocked!")

#<------------ Loops Completed ------------>

#Transfer Statement:
print("Transfer statements:")
#break:

for num in range(1,11):
    if num % 2 == 0:
        break
    else:
        print(num)

#continue:

for num in range(1,11):
    if num % 2 == 0:
        continue
    else:
        print(num)

#pass:

for num in range(1,11):
    if num % 2 == 0:
        pass
    else:
        print(num)

#<------------ Transfer Statements Completed ------------>