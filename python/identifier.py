#<---------------------- Identifier ---------------------->

''' Identifier=> Identifier is nothing but name in python program. It can be a class_name, function_name,
                variable_name, module_name.
                
            => Rules to define identifier in Python:
                
                ->Allowed character:
                    (a) alphabet (uppercase or lowercase)-> both will be treated separately.
                    (b) digits (0-9)
                    (c) underscore ( _ )
                
                ->Should not be started with digit. (e.g. 9a-> is not allowed)
                ->Case Sensitive: uppercase and lowercase are treated separately.
                ->we can't use reserved words (keyswords: these are already defined in the python and 
                    have some function)'''

#<------------ Practical ------------>

#Different types of variables with mix of uppercase and lowercase will be treated separately.
var=10
Var=20
VAR=30
var_21=40

print(var)
print(Var)
print(VAR)
print(var_21)

#printing using class and object:

class A:
    def m1(self):
      print("Akhilesh")
      print("Ankush")
      print("Ankit")
      
r=A()
r.m1()

#<------------ Identifiers Complete ------------>