'''
    - stands for single responsibility principle
    - one module or function should have only one reason to change
      means one class should have only one responsibility

    #Goal: module is easy to maintain, reuse, extend and test
     - Reusability
     - Extensibility
     - Maintainability : if one class has many functionality then 
       different team work on same class results to complications like merge-conflict,
       incompatibility

     # Example
     class BuyItem that have three function add item, claculate price and Payment.
     it has three functionality.
'''
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    def get_user(self): 
        name = self.name
        return name
    
class Product:
    def __init__(self,product_id,product_desc):
        self.product_id = product_id
        self.product_desc = product_desc

    def get_product(self):
        return self.product_id,self.product_desc   


class Payment:
    def __init__(self,amount):
        self.amount = amount

    def make_payment(self):
        amount = self.amount  
        return f'paid {amount=}'
    
payment1 = Payment(500)
p1 = payment1.make_payment()
print(p1)

user1 = User('abhi','email@email.com')
# name = user1.__dict__.get('name')
val = user1.get_user()
print(val)