
print("\n========== Welcome to Kumbhmela 2025 ==========\n")

class Customer:
    def __init__(self, name, email, gender, age, address, city, mobile_no, aadhar):
        self.name = name
        self.email = email
        self.gender = gender
        self.age = age
        self.address = address
        self.city = city
        self.mobile_no = mobile_no
        self.aadhar = aadhar

    def display_details(self):
        print("\n========== Registration Details ==========\n")
        print(f"Name: {self.name}")
        print(f"Email ID: {self.email}")
        print(f"Gender: {self.gender}")
        print(f"Age: {self.age}")
        print(f"Address: {self.address}")
        print(f"City: {self.city}")
        print(f"Mobile Number: {self.mobile_no}")
        print(f"Aadhar Number: {self.aadhar}")
        print("\n===== Thank You for Registration! =====")

name = input("Enter your Name: ")
email = input("Enter your Email ID: ")
gender = input("Enter your Gender (M/F/O): ")
age = int(input("Enter your Age: "))
address = input("Enter your Address: ")
city = input("Enter your City: ")
mobile_no = input("Enter your Mobile Number: ")
aadhar = input("Enter your Aadhar Number: ")

customer1 = Customer(name, email, gender, age, address, city, mobile_no, aadhar)
customer1.display_details()


