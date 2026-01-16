print("********* Kumbh Mela Parking **********\n")

class Parking:
    # Default charges
    CHARGE_2W = 20
    CHARGE_4W = 40
    CHARGE_HEAVY = 60

    def __init__(self, name, vehicle_no, mobile_no, vehicle_type, hours):
        self.name = name
        self.vehicle_no = vehicle_no
        self.mobile_no = mobile_no
        self.vehicle_type = vehicle_type
        self.hours = hours
        self.charge_per_hour = self.get_charge()
        self.total_amount = self.calculate_amount()

    def get_charge(self):
        """Returns the charge per hour based on vehicle type."""
        if self.vehicle_type == "2-Wheeler":
            return Parking.CHARGE_2W
        elif self.vehicle_type == "4-Wheeler":
            return Parking.CHARGE_4W
        elif self.vehicle_type == "Heavy Vehicle":
            return Parking.CHARGE_HEAVY

    def calculate_amount(self):
        """Calculates total parking amount."""
        return self.charge_per_hour * self.hours

    def print_slip(self):
        """Prints parking slip."""
        print("\n======= Parking Slip =======")
        print(f"Name: {self.name}")
        print(f"Vehicle Number: {self.vehicle_no}")
        print(f"Vehicle Type: {self.vehicle_type}")
        print(f"Charge per hour: ₹{self.charge_per_hour}")
        print(f"Total Hours: {self.hours}")
        print(f"Total Amount to Pay: ₹{self.total_amount}")
        print("\n===== Thank you! =====")


name = input("Enter your Name: ")
vehicle_no = input("Enter your Vehicle Number: ")
mobile_no = int(input("Enter your Mobile Number: "))

print("\nSelect Vehicle Type:")
print("1. 2-Wheeler")
print("2. 4-Wheeler")
print("3. Heavy Vehicle")

choice = input("Enter your choice (1, 2, or 3): ")

if choice == "1":
    vehicle_type = "2-Wheeler"
elif choice == "2":
    vehicle_type = "4-Wheeler"
elif choice == "3":
    vehicle_type = "Heavy Vehicle"
else:
    print("Invalid choice! Please restart the program.")
    exit()

hours = int(input("Enter parking hours: "))

parking1 = Parking(name, vehicle_no, mobile_no, vehicle_type, hours)

parking1.print_slip()
