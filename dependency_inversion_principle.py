'''
DIP: stands for Dependency inversion principle
    - High-level modules should not depend on low-level modules. 
      Both should depend on abstractions
    - The Dependency Inversion principle states that our classes should depend upon 
      interfaces or abstract classes instead of concrete classes and functions

GOAL :
     - high-level parts of the program, which have main logic, should
       not depend on low-level logic. Instead, both high-level and low-level 
       should depend on something in between, like an interface.

     - his principle helps keep the main logic insulated from specific
       implementation details  

Example :
     - if you change the small details (like switching from one database to another), 
       the important parts of your code won’t break. It makes your code easier to 
       maintain, test, and reuse.

'''