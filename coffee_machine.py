from util import safe_int_input
from data import MENU


class CoffeeMachine:

    def __init__(self, resources):
        
        self.resources = resources
        
    def check_resources(self, drink):
       for item, quantity in MENU[drink]["ingredients"].items():
           
           if quantity > self.resources.get(item, 0):
               print(f"Sorry there is not enough {item}")
               return False
           
       return True
    
    def make_coffee(self, drink):
        for item, quantity in MENU[drink]["ingredients"].items():
            self.resources[item] -= quantity
        print(f"Here is your {drink}☕. Enjoy!")

    def refill_resources(self):

        units = {
            "water" : "ml",
            "milk"  : "ml",
            "coffee": "g",
        }

        for item in self.resources:
            unit = units.get(item, "units")
            amount = safe_int_input(f"How much {item} to add ({unit})")
            self.resources[item] += amount
    

    def print_report(self):

        for item, value in self.resources.items():
            print(f"{item.capitalize()} : {value}")
        
    