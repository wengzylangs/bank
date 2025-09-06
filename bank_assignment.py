class BankAccount:
    def __init__(self, owner, balance=0, alerts_enabled=False, alert_types=None):
        self.owner = owner
        self.balance = balance
        self.is_frozen = False
        self.alerts_enabled = alerts_enabled
        self.alert_types = alert_types or []
        self.notifications = []  # store notification history

    def process_transaction(self, amount, transaction_type):
        """Handles deposits and withdrawals"""
        if self.is_frozen:
            return f"Account is frozen. {transaction_type} denied for {self.owner}"

        if amount <= 0:
            return f"{transaction_type} invalid transaction"

        if transaction_type == "Withdraw" and amount > self.balance:
            return "Insufficient funds"

        # Update balance
        if transaction_type == "Deposit":
            self.balance += amount
        elif transaction_type == "Withdraw":
            self.balance -= amount

        message = f"{transaction_type} {amount}. New balance is {self.balance}"
        self.send_alert(message)
        return message

    def deposit(self, amount):
        return self.process_transaction(amount, "Deposit")

    def withdraw(self, amount):
        return self.process_transaction(amount, "Withdraw")

    def get_balance(self):
        return f"Current balance: {self.balance}"

    def send_alert(self, message):
        """Send notification by all chosen methods and save to history"""
        if not self.alerts_enabled:
            return
        for method in self.alert_types:
            note = f"{'Email' if method == 'Email' else 'SMS'} to {self.owner}: {message}"
            print(note)
            self.notifications.append(note)

    def show_notifications(self):
        return self.notifications


class Admin:
    def freeze_account(self, account):
        account.is_frozen = True
        print(f"Admin froze {account.owner}'s account")

    def unfreeze_account(self, account):
        account.is_frozen = False
        print(f"Admin unfroze {account.owner}'s account")

# John wants both Email and SMS
john = BankAccount("John", 300, alerts_enabled=True, alert_types=["Email", "SMS"])
print(john.deposit(100))
print(john.withdraw(50))

# Grace wants only SMS
grace = BankAccount("Grace", 500, alerts_enabled=True, alert_types=["SMS"])
print(grace.withdraw(200))
print(grace.deposit(300))

# Admin freezes Grace's account
admin = Admin()
admin.freeze_account(grace)
print(grace.withdraw(50))   # denied because frozen

# Admin unfreezes Grace
admin.unfreeze_account(grace)
print(grace.deposit(100))   # works again

# Show notification log for Grace
print("\n Grace's Notification Log:")
for note in grace.show_notifications():
    print(note)
# show notification log for john
print("\n John's Notification Log:")
for note in john.show_notifications():
	print(note)
