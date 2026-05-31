import os
import re
import json
from datetime import datetime


TRANSACTIONS_FILE = "transactions.json"
ACCOUNT_FIELD_SEP = "|"


# ------------------- BANK CLASS -------------------

class Bank:

    def __init__(
        self,
        user_id,
        name,
        password,
        mobile_number,
        dob,
        balance=0.0,
        role='user',
        email="",
        address="",
        username=""
    ):

        self.user_id = user_id
        self.name = name
        self.balance = balance
        self.__password = password
        self.mobile_number = mobile_number
        self.dob = dob
        self.role = role
        self.email = email
        self.address = address
        self.username = username


    def to_line(self):

        safe_address = (
            self.address.replace("\n", " ")
            .replace(ACCOUNT_FIELD_SEP, " ")
            .strip()
        )

        return ACCOUNT_FIELD_SEP.join([
            str(self.user_id),
            self.name,
            self.__password,
            str(self.balance),
            self.mobile_number,
            safe_address,
            self.role,
            self.dob or ""
        ])


    def check_password(self, password):

        return self.__password == password


    def view_account(self):

        details = (
            f"\nAccount Details\n"
            f"Account Number : {self.user_id}\n"
            f"Name : {self.name}\n"
            f"Balance : ₹ {self.balance}\n"
            f"Mobile : {self.mobile_number}\n"
            f"Address : {self.address or 'N/A'}\n"
        )

        if self.dob:

            details += f"DOB : {self.dob}\n"

        return details


    def deposit(self, amount):

        if amount > 0:

            self.balance += amount

            return "Deposit Successful"

        return "Invalid Amount"


    def withdraw(self, amount):

        if amount <= 0:

            return "Invalid Amount"

        if amount > self.balance:

            return "Insufficient Balance"

        self.balance -= amount

        return "Withdraw Successful"


    def transaction(self, accounts, reciever_id, amount):

        if reciever_id not in accounts:

            return "Account Not Found"

        if amount <= 0:

            return "Invalid Amount"

        if amount > self.balance:

            return "Insufficient Balance"

        self.balance -= amount

        accounts[reciever_id].balance += amount

        return f"{amount} Rs. Transfer Successful"


# ------------------- ADMIN CLASS -------------------

class Admin(Bank):

    def search_user(self, accounts, user_id):

        if (
            user_id in accounts
            and accounts[user_id].role == "user"
        ):

            return accounts[user_id].view_account()

        return "User Not Found"


# ------------------- MAIN CONTROLLER -------------------

class Main:

    def __init__(self):

        self.accounts = {}

        self.transaction_history = {}

        self._next_transaction_id = 1

        if os.path.exists("accounts.txt"):

            self.load_accounts()

        if not self.accounts:

            self.exist_accounts()

            self.save_accounts()

        self.load_transactions()


    # ---------- TRANSACTION HISTORY ----------

    def load_transactions(self):

        if not os.path.exists(TRANSACTIONS_FILE):

            self.transaction_history = {}

            return

        try:

            with open(TRANSACTIONS_FILE, "r", encoding="utf-8") as f:

                data = json.load(f)

            if isinstance(data, dict) and "records" in data:

                self._migrate_old_transactions(data)

                return

            if isinstance(data, dict):

                self.transaction_history = data

            else:

                self.transaction_history = {}

        except (json.JSONDecodeError, TypeError, ValueError):

            self.transaction_history = {}


    def _migrate_old_transactions(self, data):

        self.transaction_history = {}

        self._next_transaction_id = data.get("next_id", 1)

        for old in data.get("records", []):

            if old.get("status") != "Success":

                continue

            account_key = str(old["account_number"])

            if account_key not in self.transaction_history:

                self.transaction_history[account_key] = []

            self.transaction_history[account_key].append({
                "transaction_id": old.get("transaction_id"),
                "date": old["date"],
                "time": old["time"],
                "type": old.get("transaction_type", old.get("type", "")),
                "amount": float(old["amount"]),
                "balance": float(
                    old.get("current_balance", old.get("balance", 0))
                )
            })

        self.save_transactions()


    def save_transactions(self):

        with open(TRANSACTIONS_FILE, "w", encoding="utf-8") as f:

            json.dump(self.transaction_history, f, indent=2)


    def add_transaction(
        self,
        account_number,
        transaction_type,
        amount,
        balance_after
    ):

        now = datetime.now()

        account_key = str(account_number)

        if account_key not in self.transaction_history:

            self.transaction_history[account_key] = []

        record = {
            "transaction_id": self._next_transaction_id,
            "date": now.strftime("%d-%m-%Y"),
            "time": now.strftime("%H:%M:%S"),
            "type": transaction_type,
            "amount": float(amount),
            "balance": float(balance_after)
        }

        self.transaction_history[account_key].append(record)

        self._next_transaction_id += 1

        self.save_transactions()

        return record


    def _transaction_sort_key(self, record):

        return datetime.strptime(
            f"{record['date']} {record['time']}",
            "%d-%m-%Y %H:%M:%S"
        )


    def get_transactions_for_account(self, account_number):

        account_key = str(account_number)

        records = list(
            self.transaction_history.get(account_key, [])
        )

        return sorted(
            records,
            key=self._transaction_sort_key,
            reverse=True
        )


    def get_all_transactions(self):

        all_records = []

        for account_key, records in self.transaction_history.items():

            for record in records:

                entry = dict(record)

                entry["account_number"] = account_key

                all_records.append(entry)

        return sorted(
            all_records,
            key=self._transaction_sort_key,
            reverse=True
        )


    # ---------- SAVE ----------

    def save_accounts(self):

        with open("accounts.txt", "w") as f:

            for acc in self.accounts.values():

                f.write(acc.to_line() + "\n")


    # ---------- LOAD ----------

    def load_accounts(self):

        with open("accounts.txt", "r") as f:

            for line in f:

                line = line.strip()

                if line == "":

                    continue

                if ACCOUNT_FIELD_SEP in line:

                    data = line.split(ACCOUNT_FIELD_SEP)

                    uid = int(data[0])
                    name = data[1]
                    password = data[2]
                    balance = float(data[3])
                    mobile = data[4]

                    if len(data) >= 10:

                        dob = data[5]
                        role = data[6]
                        email = data[7]
                        address = data[8]
                        username = data[9]

                    elif len(data) >= 8:

                        address = data[5]
                        role = data[6]
                        dob = data[7]
                        email = ""
                        username = ""

                    else:

                        dob = data[5] if len(data) > 5 else ""
                        role = data[6] if len(data) > 6 else "user"
                        address = ""
                        email = ""
                        username = ""

                else:

                    data = line.split(",")

                    uid = int(data[0])
                    name = data[1]
                    password = data[2]
                    balance = float(data[3])
                    mobile = data[4]
                    dob = data[5]
                    role = data[6]
                    email = ""
                    address = ""
                    username = ""

                account_args = {
                    "user_id": uid,
                    "name": name,
                    "password": password,
                    "mobile_number": mobile,
                    "dob": dob,
                    "balance": balance,
                    "role": role,
                    "email": email,
                    "address": address,
                    "username": username
                }

                if role == "admin":

                    acc = Admin(**account_args)

                else:

                    acc = Bank(**account_args)

                self.accounts[uid] = acc


    # ---------- DEFAULT ADMIN ----------

    def exist_accounts(self):

        admin = Admin(
            1001,
            "Admin",
            "Admin@123",
            "9999999999",
            "01-01-2000",
            role="admin",
            address="Bank Headquarters"
        )

        self.accounts[1001] = admin


    # ---------- ACCOUNT SEARCH (ADMIN) ----------

    def search_accounts(self, query):

        query = query.strip()

        if not query:

            return []

        if query.isdigit():

            user_id = int(query)

            if user_id not in self.accounts:

                return []

            account = self.accounts[user_id]

            if account.role == "admin":

                return []

            return [account]

        search_term = query.lower()

        matches = []

        for account in self.accounts.values():

            if account.role != "user":

                continue

            if search_term in account.name.lower():

                matches.append(account)

        matches.sort(key=lambda acc: (acc.name.lower(), acc.user_id))

        return matches


    def get_account_status(self, account):

        if account.role == "admin":

            return "Admin"

        return "Active"


    # ---------- NAME VALIDATION ----------

    def validate_name(self, name):

        pattern = r"^[A-Za-z]+(?: [A-Za-z]+)*$"

        if not name:

            return "Required Field"

        elif len(name.replace(" ", "")) < 3:

            return "Please enter valid name"

        elif len(name) > 30:

            return "Too long, please enter valid name"

        elif not re.fullmatch(pattern, name):

            return "Please enter valid name"

        return True


    # ---------- ADDRESS VALIDATION ----------

    def validate_address(self, address):

        address = address.strip()

        if not address:

            return "Address is Required"

        if len(address) < 10:

            return "Please enter a complete address"

        if len(address) > 200:

            return "Address is too long"

        return True


    # ---------- CONFIRM PASSWORD VALIDATION ----------

    def validate_confirm_password(self, password, confirm_password):

        if not confirm_password:

            return "Confirm Password is Required"

        if password != confirm_password:

            return "Passwords do not match"

        return True


    # ---------- INITIAL BALANCE VALIDATION ----------

    def validate_initial_balance(self, amount_text):

        amount_text = amount_text.strip()

        if amount_text == "":

            return "Initial Balance must be 0.00 or greater."

        try:

            amount = float(amount_text)

        except ValueError:

            return "Initial Balance must be 0.00 or greater."

        if amount < 0:

            return "Minimum Initial Balance allowed is 0.00."

        return amount


    # ---------- PASSWORD VALIDATION ----------

    def validate_password(self, password):

        pattern = (
            r"^(?=.*[A-Z])"
            r"(?=.*\d)"
            r"(?=.*[^A-Za-z0-9]).{8,}$"
        )

        if not password:

            return "Required Field"

        elif not re.match(pattern, password):

            return """Password must contain:
- Minimum 8 characters
- At least 1 uppercase letter
- At least 1 number
- At least 1 special symbol"""

        return True


    # ---------- MOBILE VALIDATION ----------

    def validate_mobile(self, mobile):

        pattern = r"^[6-9]\d{9}$"

        if not mobile:

            return "Required Field"

        elif len(mobile) != 10 or not mobile.isdigit():

            return "Mobile Number must be exactly 10 digits"

        elif not re.match(pattern, mobile):

            return "Mobile Number must be exactly 10 digits"

        elif mobile == mobile[0] * 10:

            return "Please enter valid number"

        return True


    # ---------- DOB VALIDATION ----------

    def validate_dob(self, dob):

        pattern = r"^\d{2}-\d{2}-\d{4}$"

        if not re.match(pattern, dob):

            return "Please enter DOB in DD-MM-YYYY format"

        try:

            dob_obj = datetime.strptime(
                dob,
                "%d-%m-%Y"
            )

            year = dob_obj.year

            if year < 1900 or year > 2025:

                return "Please enter valid year"

        except ValueError:

            return "Please enter valid date"

        return True