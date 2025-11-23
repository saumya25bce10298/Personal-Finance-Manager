from services import ETS

class ExpenseTrackerApp:
    def __init__(self):
        self.tracker = ETS()

    def run(self):
        print("\n=== PERSONAL EXPENSE TRACKER ===")

        while True:
            print("\n1. Deposit Money")
            print("2. Withdraw Money")
            print("3. Check Balance")
            print("4. See History")
            print("5. Exit")

            choice = input("\nWhat would you like to do? ")

            if choice == "1":
                self.d_m()
            elif choice == "2":
                self.withdraw_money()
            elif choice == "3":
                self.check_balance()
            elif choice == "4":
                self.show_history()
            elif choice == "5":
                print("\nGoodbye!")
                break
            else:
                print("Invalid choice, please try again.")

    def d_m(self):
        
        amount = int(input("Enter amount to deposit: "))
        note = input("Add a note (optional): ")
        
        
        tx = self.tracker.deposit(amount, note)
        print(f"Success! Added ₹{tx.amount}. New Balance: ₹{tx.balance_after}")

    def withdraw_money(self):
       
        amount = int(input("Enter amount to withdraw: "))
        note = input("Add a note (optional): ")
        
       
        tx = self.tracker.withdraw(amount, note)
        print(f"Success! Withdrew ₹{tx.amount}. New Balance: ₹{tx.balance_after}")

    def check_balance(self):
        print(f"💰 Your Current Balance: ₹{self.tracker.balance}")

    def show_history(self):
        transactions = self.tracker.get_transactions()
        
        if not transactions:
            print("No transactions found yet.")
            return

        print("\n--- Transaction History ---")
        for tx in transactions:
            
            date = tx.timestamp.strftime('%Y-%m-%d %H:%M')
            print(f"{date} | {tx.type} | ₹{tx.amount} | {tx.note}")


if __name__ == "__main__":
    app = ExpenseTrackerApp()
    app.run()