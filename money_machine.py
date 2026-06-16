from util import safe_int_input

class MoneyMachine:

    def __init__(self, profit):
        
        self.profit = profit

    def check_transaction(self, drink_cost, money_received):

        if drink_cost > money_received:
            print(" Sorry there is not enough money. Money refunded.")
            return False, self.profit
        
        else:
            self.profit += drink_cost
            if drink_cost < money_received:
                change = round(money_received - drink_cost, 2)
                print(f" Here is ${change} in change.")

        return True, self.profit
    
    def process_coins(self):
        quarters = safe_int_input("How many quarters? ")
        dimes = safe_int_input("How many dimes? ")
        nickels = safe_int_input("How many nickels? ")
        pennies = safe_int_input("How many pennies? ")
        total = ((quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01))
        return round(total,2)