import os
from datetime import datetime
from typing import Dict

import pandas as pd


FILE_NAME = "customers.csv"


# ---------- MODEL CLASS ----------
class Customer:
    """
    One Kumbh Mela visitor / customer
    """

    def __init__(
        self,
        cust_id: str,
        name: str,
        age: int,
        gender: str,
        mobile: str,
        email: str,
        city: str,
        address: str,
        aadhar_no: str,
        visit_date: str,
        package_type: str,
    ):
        self.cust_id = cust_id
        self.name = name
        self.age = age
        self.gender = gender
        self.mobile = mobile
        self.email = email
        self.city = city
        self.address = address
        self.aadhar_no = aadhar_no
        self.visit_date = visit_date
        self.package_type = package_type

    def to_dict(self) -> Dict:
        """
        Convert object to dictionary – easy to store in pandas DataFrame
        """
        return {
            "cust_id": self.cust_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "mobile": self.mobile,
            "email": self.email,
            "city": self.city,
            "address": self.address,
            "aadhar_no": self.aadhar_no,
            "visit_date": self.visit_date,
            "package_type": self.package_type,
        }


# ---------- CONTROLLER / MANAGER CLASS ----------
class KumbhSystem:
    """
    Handles all operations related to customers
    (later you can add parking, hotel, agents, etc. as more methods/classes)
    """

    COLUMNS = [
        "cust_id",
        "name",
        "age",
        "gender",
        "mobile",
        "email",
        "city",
        "address",
        "aadhar_no",
        "visit_date",
        "package_type",
    ]

    def __init__(self, file_name: str = FILE_NAME):
        self.file_name = file_name
        self.customers_df = self._load_data()

    # ----- internal helpers -----
    def _load_data(self) -> pd.DataFrame:
        if os.path.exists(self.file_name):
            df = pd.read_csv(self.file_name)
            print(f"Loaded existing data. Total customers: {len(df)}")
        else:
            df = pd.DataFrame(columns=self.COLUMNS)
            print("No existing customer data. Starting fresh.")
        return df

    def _save_data(self):
        self.customers_df.to_csv(self.file_name, index=False)
        print(f"Data saved to {self.file_name}")

    def _generate_customer_id(self) -> str:
        """
        Generate next ID like C001, C002, ...
        """
        if self.customers_df.empty:
            return "C001"
        last_id = self.customers_df["cust_id"].iloc[-1]
        num = int(last_id[1:]) + 1
        return f"C{num:03d}"

    @staticmethod
    def _get_int(prompt: str) -> int:
        while True:
            value = input(prompt)
            try:
                return int(value)
            except ValueError:
                print("Please enter a valid number.")

    # ----- public features -----
    def register_customer(self):
        """
        Take input from user, create Customer object, store into DataFrame
        """
        print("\n------ CUSTOMER REGISTRATION ------")
        cust_id = self._generate_customer_id()
        print(f"Generated Customer ID: {cust_id}")

        name = input("Name: ")
        age = self._get_int("Age: ")
        gender = input("Gender (M/F/O): ")
        mobile = input("Mobile: ")
        email = input("Email: ")
        city = input("City: ")
        address = input("Address: ")
        aadhar_no = input("Aadhar Number: ")

        date_input = input("Visit Date (DD-MM-YYYY) or press Enter for today: ")
        if date_input.strip() == "":
            visit_date = datetime.today().strftime("%d-%m-%Y")
        else:
            visit_date = date_input

        package_type = input("Package Type (Basic/Standard/Premium): ")

        # create object
        customer = Customer(
            cust_id=cust_id,
            name=name,
            age=age,
            gender=gender,
            mobile=mobile,
            email=email,
            city=city,
            address=address,
            aadhar_no=aadhar_no,
            visit_date=visit_date,
            package_type=package_type,
        )

        # add to DataFrame
        self.customers_df = pd.concat(
            [self.customers_df, pd.DataFrame([customer.to_dict()])],
            ignore_index=True,
        )

        print("\nCustomer registered successfully!")
        print(self.customers_df.tail(1))

    def show_all_customers(self):
        if self.customers_df.empty:
            print("\nNo customers registered yet.")
        else:
            print("\n------ ALL CUSTOMERS ------")
            print(self.customers_df)

    def run_menu(self):
        """
        Simple menu-driven interface
        """
        while True:
            print("\n========== KUMBH MELA SYSTEM ==========")
            print("1. Register New Customer")
            print("2. Show All Customers")
            print("3. Save & Exit")
            choice = input("Enter your choice (1/2/3): ").strip()

            if choice == "1":
                self.register_customer()
            elif choice == "2":
                self.show_all_customers()
            elif choice == "3":
                self._save_data()
                print("Exiting... Bye!")
                break
            else:
                print("Invalid choice. Please try again.")
                

# ---------- MAIN ----------
if __name__ == "__main__":
    system = KumbhSystem()
    system.run_menu()
