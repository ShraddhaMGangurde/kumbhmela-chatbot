print("\n********* Kumbh Mela – Business / Shop Registration 2025 *********\n")

class Business:
    def __init__(
        self,
        business_id,
        shop_no,
        lane_no,
        area,
        business_name,
        owner_name,
        business_type,
        license_no,
        contact_no
    ):
        self.business_id = business_id
        self.shop_no = shop_no
        self.lane_no = lane_no
        self.area = area
        self.business_name = business_name
        self.owner_name = owner_name
        self.business_type = business_type
        self.license_no = license_no
        self.contact_no = contact_no

    def display(self):
        print("\n----- Business / Shop Details -----")
        print(f"Business ID   : {self.business_id}")
        print(f"Shop No       : {self.shop_no}")
        print(f"Lane No       : {self.lane_no}")
        print(f"Area / Zone   : {self.area}")
        print(f"Business Name : {self.business_name}")
        print(f"Owner Name    : {self.owner_name}")
        print(f"Business Type : {self.business_type}")
        print(f"License No    : {self.license_no}")
        print(f"Contact No    : {self.contact_no}")
        print("-----------------------------------------")


class BusinessSystem:
    def __init__(self):
        self.businesses = self.default_businesses()  # Load default shops

    def default_businesses(self):
        """Creates a default list of 6 businesses already registered."""
        return [
            Business("B001", "S10", "L1", "Ramkund", "Maha Prasad Center", "Ramesh Shinde", "Food Stall", "LIC2025A", "9876543210"),
            Business("B002", "S21", "L3", "Panchvati", "Puja Samagri Store", "Meena Kale", "Puja Items", "LIC2025B", "9123456780"),
            Business("B003", "S05", "L2", "Gadkari Chowk", "Nashik Tea House", "Suresh Pawar", "Tea Stall", "LIC2025C", "9801234567"),
            Business("B004", "S32", "L5", "Trimbak Road", "Sai Medical Store", "Deepak Jadhav", "Medical Shop", "LIC2025D", "9090909090"),
            Business("B005", "S12", "L4", "CBS Stand", "General Bazaar", "Priya Deshmukh", "General Store", "LIC2025E", "9812345678"),
            Business("B006", "S18", "L2", "Sector A", "Clothes & Accessories", "Anjali More", "Clothing Stall", "LIC2025F", "9867543210")
        ]

    def generate_business_id(self):
        """Generate next ID like B007, B008..."""
        last_id = self.businesses[-1].business_id
        num = int(last_id[1:]) + 1
        return f"B{num:03d}"

    def register_business(self):
        print("\n----- Register New Business / Shop -----")

        business_id = self.generate_business_id()
        print("Generated Business ID:", business_id)

        shop_no = input("Enter Shop Number (e.g. S12): ")
        lane_no = input("Enter Lane Number (e.g. L1, L2): ")
        area = input("Enter Area / Zone (e.g. Ramkund, Sector A): ")

        business_name = input("Enter Business / Shop Name: ")
        owner_name = input("Enter Owner Name: ")

        print("\nExamples: Food Stall, Puja Items, Medical, Tea Stall, Clothing, etc.")
        business_type = input("Enter Business Type: ")

        license_no = input("Enter License / Permit Number: ")
        contact_no = input("Enter Contact Mobile Number: ")

        new_business = Business(
            business_id, shop_no, lane_no, area,
            business_name, owner_name, business_type,
            license_no, contact_no
        )

        self.businesses.append(new_business)
        print("\nBusiness Registered Successfully!")
        new_business.display()

    def show_all_businesses(self):
        if not self.businesses:
            print("\nNo businesses registered yet.")
        else:
            print("\n========== All Registered Businesses / Shops ==========")
            for b in self.businesses:
                b.display()

    def run(self):
        while True:
            print("\n********* Business Module – Kumbh Mela 2025 *********")
            print("1. Show All Default + New Businesses")
            print("2. Register New Business / Shop")
            print("3. Exit")
            choice = input("Enter your choice (1/2/3): ")

            if choice == "1":
                self.show_all_businesses()
            elif choice == "2":
                self.register_business()
            elif choice == "3":
                print("Exiting Business Module...")
                break
            else:
                print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    system = BusinessSystem()
    system.run()
