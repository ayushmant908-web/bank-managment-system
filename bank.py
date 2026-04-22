# Bank Services
from database import *
import datetime


class Bank:
    def __init__(self, username, account_number):
        self.__username = username
        self.__account_number = account_number


        self.safe_username = self.__username.replace(" ", "_")

    def create_transaction_table(self):
        db_query(f"""
        CREATE TABLE IF NOT EXISTS {self.safe_username}_transaction (
            timedate VARCHAR(30),
            account_number INTEGER,
            remarks VARCHAR(50),
            amount INTEGER
        );
        """)

    def balanceequiry(self):
        temp = db_query(
            f"SELECT balance FROM customers WHERE username = '{self.__username}';")
        print(f"{self.__username} Balance is {temp[0][0]}")

    def deposit(self, amount):
        temp = db_query(
            f"SELECT balance FROM customers WHERE username = '{self.__username}';")

        new_balance = temp[0][0] + amount

        db_query(
            f"UPDATE customers SET balance = {new_balance} WHERE username = '{self.__username}';")

        self.balanceequiry()

        db_query(f"""
        INSERT INTO {self.safe_username}_transaction VALUES (
            '{datetime.datetime.now()}',
            {self.__account_number},
            'Amount Deposit',
            {amount}
        );
        """)

        print(f"{self.__username} Amount Deposited Successfully")

    def withdraw(self, amount):
        temp = db_query(
            f"SELECT balance FROM customers WHERE username = '{self.__username}';")

        if amount > temp[0][0]:
            print("Insufficient Balance Please Deposit Money")
        else:
            new_balance = temp[0][0] - amount

            db_query(
                f"UPDATE customers SET balance = {new_balance} WHERE username = '{self.__username}';")

            self.balanceequiry()

            db_query(f"""
            INSERT INTO {self.safe_username}_transaction VALUES (
                '{datetime.datetime.now()}',
                {self.__account_number},
                'Amount Withdraw',
                {amount}
            );
            """)

            print(f"{self.__username} Amount Withdraw Successfully")

    def fundtransfer(self, receive, amount):
        temp = db_query(
            f"SELECT balance FROM customers WHERE username = '{self.__username}';")

        if amount > temp[0][0]:
            print("Insufficient Balance Please Deposit Money")
        else:
            temp2 = db_query(
                f"SELECT balance FROM customers WHERE account_number = {receive};")

            if temp2 == []:
                print("Account Number Does not Exist")
            else:
                new_sender_balance = temp[0][0] - amount
                new_receiver_balance = temp2[0][0] + amount

                db_query(
                    f"UPDATE customers SET balance = {new_sender_balance} WHERE username = '{self.__username}';")

                db_query(
                    f"UPDATE customers SET balance = {new_receiver_balance} WHERE account_number = {receive};")

                receiver_username = db_query(
                    f"SELECT username FROM customers WHERE account_number = {receive};")[0][0]

                safe_receiver = receiver_username.replace(" ", "_")

                self.balanceequiry()

                # Receiver entry
                db_query(f"""
                INSERT INTO {safe_receiver}_transaction VALUES (
                    '{datetime.datetime.now()}',
                    {self.__account_number},
                    'Fund Transfer From {self.__account_number}',
                    {amount}
                );
                """)

                # Sender entry
                db_query(f"""
                INSERT INTO {self.safe_username}_transaction VALUES (
                    '{datetime.datetime.now()}',
                    {self.__account_number},
                    'Fund Transfer -> {receive}',
                    {amount}
                );
                """)

                print(f"{self.__username} Transfer Successful")