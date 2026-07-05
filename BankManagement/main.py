from __future__ import annotations

import json
import random
import string
from pathlib import Path
from typing import Any


class BankError(Exception):
    """Raised when a bank operation cannot be completed."""


class Bank:
    def __init__(self, database: str | Path | None = None) -> None:
        self.database = Path(database) if database else Path(__file__).with_name("data.json")
        self.database.parent.mkdir(parents=True, exist_ok=True)
        self.data = self._load_data()

    def _load_data(self) -> list[dict[str, Any]]:
        if not self.database.exists():
            self._save_data([])
            return []

        try:
            with self.database.open("r", encoding="utf-8") as file:
                data = json.load(file)
        except json.JSONDecodeError:
            return []

        return data if isinstance(data, list) else []

    def _save_data(self, data: list[dict[str, Any]] | None = None) -> None:
        if data is not None:
            self.data = data

        with self.database.open("w", encoding="utf-8") as file:
            json.dump(self.data, file, indent=2)

    def _generate_account_no(self) -> str:
        characters = string.ascii_uppercase + string.digits

        while True:
            account_no = "".join(random.choices(characters, k=8))
            if self._find_account(account_no) is None:
                return account_no

    def _find_account(self, account_no: str) -> dict[str, Any] | None:
        account_no = account_no.strip().upper()

        for account in self.data:
            if str(account.get("accountNo", "")).upper() == account_no:
                return account

        return None

    def _authenticate(self, account_no: str, pin: str | int) -> dict[str, Any]:
        account = self._find_account(account_no)

        if account is None:
            raise BankError("Account not found.")

        if str(account.get("pin")) != self._validate_pin(pin):
            raise BankError("Incorrect PIN.")

        return account

    def _validate_pin(self, pin: str | int) -> str:
        pin_text = str(pin).strip()

        if not pin_text.isdigit() or len(pin_text) != 4:
            raise BankError("PIN must be exactly 4 digits.")

        return pin_text

    def _validate_amount(self, amount: str | int | float, action: str) -> float:
        try:
            value = float(amount)
        except (TypeError, ValueError) as exc:
            raise BankError("Amount must be a valid number.") from exc

        if value <= 0:
            raise BankError("Amount must be greater than 0.")

        if action == "deposit" and value >= 10000:
            raise BankError("Deposit amount must be smaller than 10000.")

        return round(value, 2)

    def create_account(self, name: str, age: str | int, email: str, pin: str | int) -> dict[str, Any]:
        name = name.strip()
        email = email.strip()

        if not name:
            raise BankError("Name is required.")

        if "@" not in email or "." not in email:
            raise BankError("Enter a valid email address.")

        try:
            age_value = int(age)
        except (TypeError, ValueError) as exc:
            raise BankError("Age must be a valid number.") from exc

        if age_value < 18:
            raise BankError("Account holder must be at least 18 years old.")

        account = {
            "name": name,
            "age": age_value,
            "email": email,
            "accountNo": self._generate_account_no(),
            "pin": self._validate_pin(pin),
            "balance": 0.0,
        }
        self.data.append(account)
        self._save_data()
        return account.copy()

    def deposit_money(self, account_no: str, pin: str | int, amount: str | int | float) -> float:
        account = self._authenticate(account_no, pin)
        value = self._validate_amount(amount, "deposit")
        account["balance"] = round(float(account.get("balance", 0)) + value, 2)
        self._save_data()
        return account["balance"]

    def withdraw_money(self, account_no: str, pin: str | int, amount: str | int | float) -> float:
        account = self._authenticate(account_no, pin)
        value = self._validate_amount(amount, "withdraw")
        balance = float(account.get("balance", 0))

        if balance < value:
            raise BankError(f"Insufficient balance. Current balance: {balance:.2f}.")

        account["balance"] = round(balance - value, 2)
        self._save_data()
        return account["balance"]

    def get_account_details(self, account_no: str, pin: str | int) -> dict[str, Any]:
        account = self._authenticate(account_no, pin)
        details = account.copy()
        details.pop("pin", None)
        return details

    def update_details(
        self,
        account_no: str,
        pin: str | int,
        name: str | None = None,
        email: str | None = None,
        new_pin: str | int | None = None,
    ) -> dict[str, Any]:
        account = self._authenticate(account_no, pin)

        if name is not None:
            name = name.strip()
            if not name:
                raise BankError("Name cannot be empty.")
            account["name"] = name

        if email is not None:
            email = email.strip()
            if "@" not in email or "." not in email:
                raise BankError("Enter a valid email address.")
            account["email"] = email

        if new_pin is not None:
            account["pin"] = self._validate_pin(new_pin)

        self._save_data()
        return self.get_account_details(account_no, account["pin"])

    def delete_account(self, account_no: str, pin: str | int) -> dict[str, Any]:
        account = self._authenticate(account_no, pin)
        self.data.remove(account)
        self._save_data()

        deleted = account.copy()
        deleted.pop("pin", None)
        return deleted

    def createAccount(self) -> None:
        try:
            account = self.create_account(
                input("Enter your Name: "),
                input("Enter your Age: "),
                input("Enter your email: "),
                input("Enter a 4 digit pin: "),
            )
            print(f"Account created. Account No: {account['accountNo']}")
        except BankError as err:
            print(err)

    def depositMoney(self) -> None:
        try:
            balance = self.deposit_money(
                input("Enter your Account Number: "),
                input("Enter your PIN: "),
                input("Enter amount to deposit: "),
            )
            print(f"Amount deposited successfully. New balance: {balance:.2f}")
        except BankError as err:
            print(err)

    def withdrawMoney(self) -> None:
        try:
            balance = self.withdraw_money(
                input("Enter your Account Number: "),
                input("Enter your PIN: "),
                input("Enter amount to withdraw: "),
            )
            print(f"Amount withdrawn successfully. New balance: {balance:.2f}")
        except BankError as err:
            print(err)

    def showDetails(self) -> None:
        try:
            account = self.get_account_details(
                input("Enter your Account Number: "),
                input("Enter your PIN: "),
            )
            print("\n--- Account Details ---")
            print(f"Name: {account['name']}")
            print(f"Age: {account['age']}")
            print(f"Email: {account['email']}")
            print(f"Account Number: {account['accountNo']}")
            print(f"Balance: {account['balance']:.2f}")
            print("------------------------\n")
        except BankError as err:
            print(err)

    def updateDetails(self) -> None:
        try:
            account_no = input("Enter your Account Number: ")
            pin = input("Enter your PIN: ")

            print("\nWhat would you like to update?")
            print("1. Name")
            print("2. Email")
            print("3. PIN")

            choice = input("Enter your choice (1-3): ")

            if choice == "1":
                self.update_details(account_no, pin, name=input("Enter new name: "))
                print("Name updated successfully!")
            elif choice == "2":
                self.update_details(account_no, pin, email=input("Enter new email: "))
                print("Email updated successfully!")
            elif choice == "3":
                self.update_details(account_no, pin, new_pin=input("Enter new 4-digit PIN: "))
                print("PIN updated successfully!")
            else:
                print("Invalid choice!")
        except BankError as err:
            print(err)

    def deleteAccount(self) -> None:
        try:
            account_no = input("Enter your Account Number: ")
            pin = input("Enter your PIN: ")
            confirmation = input("Are you sure you want to delete your account? (yes/no): ")

            if confirmation.strip().lower() == "yes":
                self.delete_account(account_no, pin)
                print("Account deleted successfully!")
            else:
                print("Deletion cancelled.")
        except BankError as err:
            print(err)


def run_cli() -> None:
    bank = Bank()

    actions = {
        "1": bank.createAccount,
        "2": bank.depositMoney,
        "3": bank.withdrawMoney,
        "4": bank.showDetails,
        "5": bank.updateDetails,
        "6": bank.deleteAccount,
    }

    while True:
        print("\nWelcome to Banwari Bank")
        print("Press 1 for creating an Account")
        print("Press 2 for Money Deposit")
        print("Press 3 for Money Withdrawal")
        print("Press 4 for showing Details")
        print("Press 5 for updating Details")
        print("Press 6 to delete the Account")
        print("Press 7 to exit")

        action = input("Provide a valid input: ").strip()

        if action == "7":
            print("Thank you for using Banwari Bank.")
            break

        selected_action = actions.get(action)
        if selected_action:
            selected_action()
        else:
            print("Invalid input")


if __name__ == "__main__":
    run_cli()
