#<---------------------- Control Flow ---------------------->

'''
    Flow Control=> It describes the order in which the statements will be executed at runtime.
    
    Control Flow:
        (a) Conditional Statement:
            ->if,else-if, else

        (b) Iterative Statement(loops):
            ->for,while loop

        (c) Transfer Statement:
            ->break, continue, pass
            '''
'''
    (A) Conditional Statement: 
     => Syntax:-> (1) if condition:
                        statement;
                    else:
                        statement;
                  (2)if condition:
                        statement;
                    elif condition:
                        statement;
                    else:
                        statement;
                '''

#<------------ Practical ------------>

a=int(input("Enter a number: "))

if a % 2 ==0:
    print("The number is even")
else:
    print("The number is odd")

age=int(input("Enter your age: "))

if age==18:
    print("You are new voter")
elif age>18 and age<60:
    print("You are not eligible for online voting but eligible for offline voting")
elif age>=60:
    print("You are eligible to vote online or at home")
else:
    print("You are not eligible to vote")


#<------------ Conditional Statement Completed ------------>