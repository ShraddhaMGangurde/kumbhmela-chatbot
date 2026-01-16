print("********* Kumbh Mela Parking Allotment – 2025 **********\n")

class ParkingAllotment:
    
    CHARGE_2W = 20
    CHARGE_4W = 40
    CHARGE_HEAVY = 60

    def __init__(
        self,
        name,
        mobile_no,
        vehicle_no,
        vehicle_type,
        lane_no,
        place_no,
        location,
        hours
    ):
        self.name = name
        self.mobile_no = mobile_no
        self.vehicle_no = vehicle_no
        self.vehicle_type = vehicle_type
        self.lane_no = lane_no          
        self.place_no = place_no        
        self.location = location        
        self.hours = hours

        self.charge_per_hour = self.get_charge_per_hour()
        self.total_amount = self.calculate_total()

    def get_charge_per_hour(self):
        """Return parking charge as per vehicle type."""
        if self.vehicle_type == "2-Wheeler":
            return ParkingAllotment.CHARGE_2W
        elif self.vehicle_type == "4-Wheeler":
            return ParkingAllotment.CHARGE_4W
        elif self.vehicle_type == "Heavy Vehicle":
            return ParkingAllotment.CHARGE_HEAVY
        else:
            return 0

    def calculate_total(self):
        return self.charge_per_hour * self.hours

    def print_slip(self):
        print("\n========== PARKING ALLOTMENT SLIP ==========\n")
        print(f"Name           : {self.name}")
        print(f"Mobile Number  : {self.mobile_no}")
        print(f"Vehicle Number : {self.vehicle_no}")
        print(f"Vehicle Type   : {self.vehicle_type}")
        print(f"Parking Location : {self.location}")
        print(f"Lane Number    : {self.lane_no}")
        print(f"Place/Slot No. : {self.place_no}")
        print(f"Hours Parked   : {self.hours}")
        print(f"Charge per Hour: ₹{self.charge_per_hour}")
        print(f"Total Amount   : ₹{self.total_amount}")
        print("\n===== Thank you! Drive Safely. =====\n")


class ParkingSystem:
    def __init__(self):
        self.allotments = []  

    def create_allotment(self):
        print("\n----- New Parking Allotment -----")
        name = input("Enter your Name: ")
        mobile_no = input("Enter your Mobile Number: ")
        vehicle_no = input("Enter your Vehicle Number: ")

        print("\nSelect Vehicle Type:")
        print("1. 2-Wheeler")
        print("2. 4-Wheeler")
        print("3. Heavy Vehicle")

        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            vehicle_type = "2-Wheeler"
        elif choice == "2":
            vehicle_type = "4-Wheeler"
        elif choice == "3":
            vehicle_type = "Heavy Vehicle"
        else:
            print("Invalid choice! Allotment cancelled.")
            return

        print("\n--- Allotment Location Details ---")
        location = input("Enter Parking Location (e.g. Main Gate, Sector A): ")
        lane_no = input("Enter Lane Number (e.g. L1, L2): ")
        place_no = input("Enter Place/Slot Number: ")

        hours = int(input("Enter parking hours: "))

        allotment = ParkingAllotment(
            name=name,
            mobile_no=mobile_no,
            vehicle_no=vehicle_no,
            vehicle_type=vehicle_type,
            lane_no=lane_no,
            place_no=place_no,
            location=location,
            hours=hours
        )

        self.allotments.append(allotment)
        print("\nParking Allotted Successfully!")
        allotment.print_slip()

    def show_all_allotments(self):
        if not self.allotments:
            print("\nNo parking allotments yet.")
        else:
            print("\n***** All Parking Allotments *****")
            for allotment in self.allotments:
                allotment.print_slip()

    def run(self):
        while True:
            print("********* Parking Allotment Module *********")
            print("1. New Parking Allotment")
            print("2. Show All Allotments")
            print("3. Exit")
            choice = input("Enter your choice (1/2/3): ")

            if choice == "1":
                self.create_allotment()
            elif choice == "2":
                self.show_all_allotments()
            elif choice == "3":
                print("Exiting Parking Allotment Module...")
                break
            else:
                print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    system = ParkingSystem()
    system.run()
