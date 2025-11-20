'''
LSP : stands for liskovs substitution principle
     - Derived or child classes must be substitutable for their base or parent classes.
     any class that is the child of a parent class should be usable in place of 
     its parent without any unexpected behaviour.

#GOAL:
      - we can easily substitute the behavior of parent class with the child class:
      - like if we use the child class instead of parent class the logic 
        should not be changed
      - principles apply to any system where interchangeable components follow a
        shared contract or behavior, such as pluggable functions or API interfaces.
'''
class Rectangle:
    def __init__(self,height,width):
        self.height = height
        self.width = width
        return self.width * self.height

    def getWidth(self):
        return self.width

    def getHeight(self):
        return self.height

    def setWidth(self, w):
        self.width = w

    def setHeight(self, h):
        self.height = h

# Derived class for squares
class Square(Rectangle):
    def __init__(self, size):
        super().__init__(size,size )

    def setWidth(self, w):
        self.width = self.height = w 

'''
- To see a potential violation of LSP,consider what would happen if you were 
  to use the Square class in a context expecting a Rectangle:
- If you substitute a Square where a Rectangle is expected, changing just 
  the width or height would lead to unexpected results because it will change 
  both dimensions.
'''