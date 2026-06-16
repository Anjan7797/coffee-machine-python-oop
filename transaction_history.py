
class TransactionHistory:

    def __init__(self, history):
        
        self.history = history

    def add_transaction(self, drink, cost):

        self.history.append(
            {
                "drink" : drink,
                "cost"  : cost,
            }
        )

    
    def show_history(self):

        if not self.history:
            print("No transaction history yet.")
        
        else:
            print("\n🧾 Transaction History")
            print('-' * 30 )
            for item in self.history:
                print(f"{item['drink']} - ${item['cost']}")