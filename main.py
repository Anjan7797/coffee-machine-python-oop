from data import MENU
from coffee_machine import CoffeeMachine
from money_machine import MoneyMachine
from storage_manager import StorageManager
from transaction_history import TransactionHistory


storage = StorageManager()
resource, profit, history = storage.load_data()
coffee_machine = CoffeeMachine(resources=resource)
money_machine = MoneyMachine(profit= profit)
history_manager = TransactionHistory(history= history)


machine_is_on = True
while machine_is_on:

    print("\n☕ Coffee Menu")
    print("-" * 30)
    for item in MENU:
        price = MENU[item]["cost"]
        print(f"{item} (${price})")

    print("Type 'refill' or 'report' or 'history' or 'off' ")

    user_choice = input("Your choice: ").lower().strip()

    if user_choice == "off":
        print("Machine has successfully switch off.")
        machine_is_on = False
    
    elif user_choice == "refill":
        coffee_machine.refill_resources()
    
    elif user_choice == "report":
        coffee_machine.print_report()
        print(f"Money : ${money_machine.profit}")
    
    elif user_choice == "history":
        history_manager.show_history()
    
    elif user_choice in MENU:
        if coffee_machine.check_resources(user_choice):
            money = money_machine.process_coins()
            success = money_machine.check_transaction(
                drink_cost=MENU[user_choice]["cost"], 
                money_received = money)
            if success:
                coffee_machine.make_coffee(user_choice)
                history_manager.add_transaction(
                    drink = user_choice,
                    cost = MENU[user_choice]["cost"]
                )
                storage.save_data(
                    resources = coffee_machine.resources,
                    profit = money_machine.profit,
                    history = history_manager.history
                )

    else:
        print("Please choose a valid option.")