'''
Stands for Open close principle
 - one module should be open for extension but close for modification 
   without changing the behaviourof module(you should be able to add 
   new features and functionalities to your application but you are not 
   allowed to change existing code)
 # GOAL::
 - prevent bugs in already tested and stable code
 # what to do
 - use inheritence, interfaces and abstract classes.

'''
from abc import ABC, abstractmethod

class PaymentInterface(ABC):  # Payment interface class is working as interface
    @abstractmethod           # abstract class implementation/Virtual function
    def make_payment(self, amount):
        pass

class UpiPayment(PaymentInterface):
    def make_payment(self, amount):
        print("UPI Payment ")
