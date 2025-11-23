from datetime import datetime
from typing import List
from models import Transaction
import storage


class ExpenseTrackerError(Exception):
    pass


class InvalidAmountError(ExpenseTrackerError):
    pass


class InsufficientFundsError(ExpenseTrackerError):
    pass


class ETS:
    def init(self) -> None:
        storage.init_storage()
        self.bal: int = storage.load_balance()

    @property
    def balance(self) -> int:
        return self.bal

    def validate_amt(self, amount: int) -> int:
        if amount <= 0:
            raise InvalidAmountError("Invalid amount — must be positive.")
        return amount

    def deposit(self, amount: int, note: str = "") -> Transaction:
        self.validate_amt(amount)
        self.bal += amount
        storage.save_balance(self.bal)

        tx = Transaction(
            timestamp=datetime.now(),
            type="DEPOSIT",
            amount=amount,
            bal_aft=self.bal,
            note=note,
        )
        storage.append_transaction(tx)
        return tx

    def withdraw(self, amount: int, note: str = "") -> Transaction:
        self.validate_amt(amount)
        if amount > self.bal:
            raise InsufficientFundsError(
                f"Balance insufficient. You have only ₹{self.bal}."
            )
        self.bal -= amount
        storage.save_balance(self.bal)

        tx = Transaction(
            timestamp=datetime.now(),
            type="WITHDRAW",
            amount=amount,
            bal_aft=self.bal,
            note=note,
        )
        storage.append_transaction(tx)
        return tx

    def get_transactions(self) -> List[Transaction]:
        return storage.load_transaction()
