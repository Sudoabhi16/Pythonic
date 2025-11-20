'''
ISP: stands for interface segregation principle
     - This principle is the first principle that applies to Interfaces 
       instead of classes in SOLID 
     - it is similar to the single responsibility principle
     - do not force any client to implement an interface which is irrelevant to them
     -   

'''

from abc import ABC, abstractmethod

# Interface for vegetarian menu
class IVegetarianMenu(ABC):
    @abstractmethod
    def getVegetarianItems(self):
        pass

# Interface for non-vegetarian menu
class INonVegetarianMenu(ABC):
    @abstractmethod
    def getNonVegetarianItems(self):
        pass

# Interface for drinks menu
class IDrinkMenu(ABC):
    @abstractmethod
    def getDrinkItems(self):
        pass

# Class for vegetarian menu
class VegetarianMenu(IVegetarianMenu):
    def getVegetarianItems(self):
        return ["Vegetable Curry", "Paneer Tikka", "Salad"]

# Class for non-vegetarian menu
class NonVegetarianMenu(INonVegetarianMenu):
    def getNonVegetarianItems(self):
        return ["Chicken Curry", "Fish Fry", "Mutton Biryani"]

# Class for drinks menu
class DrinkMenu(IDrinkMenu):
    def getDrinkItems(self):
        return ["Water", "Soda", "Juice"]

# Function to display menu items for a vegetarian customer
def displayVegetarianMenu(menu):
    print("Vegetarian Menu:")
    for item in menu.getVegetarianItems():
        print(f"- {item}")

# Function to display menu items for a non-vegetarian customer
def displayNonVegetarianMenu(menu):
    print("Non-Vegetarian Menu:")
    for item in menu.getNonVegetarianItems():
        print(f"- {item}")

def main():
    vegMenu = VegetarianMenu()
    nonVegMenu = NonVegetarianMenu()
    drinkMenu = DrinkMenu()

    displayVegetarianMenu(vegMenu)
    displayNonVegetarianMenu(nonVegMenu)

if __name__ == "__main__":
    main()