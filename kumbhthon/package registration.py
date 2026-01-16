print("\n********* Kumbh Mela Package Registration – 2025 *********\n")

class Package:
    def __init__(self, code, name, duration_days, stay_type,
                 meals, transport, darshan_type,
                 price_per_person, itinerary):
        self.code = code
        self.name = name
        self.duration_days = duration_days
        self.stay_type = stay_type
        self.meals = meals
        self.transport = transport
        self.darshan_type = darshan_type
        self.price_per_person = price_per_person
        self.itinerary = itinerary

    def show_details(self):
        print(f"\n----- {self.name} Package ({self.code}) -----")
        print(f"Duration       : {self.duration_days} days")
        print(f"Stay Type      : {self.stay_type}")
        print(f"Meals          : {self.meals}")
        print(f"Transport      : {self.transport}")
        print(f"Darshan Type   : {self.darshan_type}")
        print(f"Price / Person : ₹{self.price_per_person}")
        print("Itinerary:")
        print(self.itinerary)
        print("-------------------------------------------")


class PackageBooking:
    def __init__(self, customer_name, mobile_no, package, no_of_people, start_date):
        self.customer_name = customer_name
        self.mobile_no = mobile_no
        self.package = package
        self.no_of_people = no_of_people
        self.start_date = start_date
        self.total_amount = self.calculate_total()

    def calculate_total(self):
        return self.no_of_people * self.package.price_per_person

    def print_booking_slip(self):
        print("\n========== PACKAGE BOOKING SLIP ==========\n")
        print(f"Customer Name : {self.customer_name}")
        print(f"Mobile Number : {self.mobile_no}")
        print(f"Package       : {self.package.name} ({self.package.code})")
        print(f"Start Date    : {self.start_date}")
        print(f"No. of People : {self.no_of_people}")
        print(f"Amount / Person : ₹{self.package.price_per_person}")
        print(f"Total Amount    : ₹{self.total_amount}")

        print("\n--- Package Details ---")
        print(f"Duration    : {self.package.duration_days} days")
        print(f"Stay Type   : {self.package.stay_type}")
        print(f"Meals       : {self.package.meals}")
        print(f"Transport   : {self.package.transport}")
        print(f"Darshan     : {self.package.darshan_type}")
        print("\nItinerary:")
        print(self.package.itinerary)
        print("\n===== Thank you for booking! =====\n")

class PackageSystem:
    def __init__(self):
        self.packages = self._create_default_packages()
        self.bookings = []

    def _create_default_packages(self):
        """
        Create 3 default packages: Basic, Standard, Premium
        You can change details/price as you like.
        """
        basic_itinerary = (
            "- Day 1: Arrival at Kumbh area\n"
            "  • Check-in to dormitory stay\n"
            "  • Evening Ganga Aarti darshan\n"
            "  • Next day morning general snan (holy dip) & departure"
        )

        standard_itinerary = (
            "- Day 1: Arrival & check-in to standard hotel\n"
            "  • Local sightseeing + evening aarti\n"
            "- Day 2: Early morning snan & temple darshan\n"
            "  • Guided visit to important ghats & markets\n"
            "  • Departure in the evening"
        )

        premium_itinerary = (
            "- Day 1: Arrival in AC transport & 3-star hotel check-in\n"
            "  • VIP Ganga Aarti viewing\n"
            "- Day 2: Early morning VIP snan & special darshan\n"
            "  • Local sightseeing with dedicated guide\n"
            "- Day 3: Relaxed breakfast, shopping time & drop back"
        )

        basic = Package(
            code="B",
            name="Basic",
            duration_days=1,
            stay_type="Dormitory / Hall stay",
            meals="Breakfast only",
            transport="Group non-AC bus (local transfers)",
            darshan_type="General Snan & Ganga Aarti view",
            price_per_person=1500,
            itinerary=basic_itinerary
        )

        standard = Package(
            code="S",
            name="Standard",
            duration_days=2,
            stay_type="Standard hotel (non-AC / AC shared)",
            meals="Breakfast + Dinner",
            transport="Shared AC vehicle (local transfers)",
            darshan_type="Guided Snan & temple darshan",
            price_per_person=3000,
            itinerary=standard_itinerary
        )

        premium = Package(
            code="P",
            name="Premium",
            duration_days=3,
            stay_type="3-star hotel / premium stay",
            meals="All meals included (B/L/D)",
            transport="AC vehicle with pick-up & drop",
            darshan_type="VIP Snan + special darshan + guide",
            price_per_person=6000,
            itinerary=premium_itinerary
        )

        return {
            "B": basic,
            "S": standard,
            "P": premium
        }

    def show_all_packages(self):
        print("\n===== AVAILABLE PACKAGES =====")
        for pkg in self.packages.values():
            pkg.show_details()

    def select_package(self):
        print("\nSelect Package:")
        print("B - Basic")
        print("S - Standard")
        print("P - Premium")
        choice = input("Enter package code (B/S/P): ").upper()

        if choice in self.packages:
            return self.packages[choice]
        else:
            print("Invalid package code!")
            return None

    def register_package_booking(self):
        print("\n----- Package Booking -----")
        customer_name = input("Enter Customer Name: ")
        mobile_no = input("Enter Mobile Number: ")
        start_date = input("Enter Start Date (DD-MM-YYYY): ")
        no_of_people = int(input("Enter Number of People: "))

        self.show_all_packages()
        selected_package = self.select_package()

        if selected_package is None:
            print("Booking cancelled due to invalid package selection.")
            return

        booking = PackageBooking(
            customer_name=customer_name,
            mobile_no=mobile_no,
            package=selected_package,
            no_of_people=no_of_people,
            start_date=start_date
        )

        self.bookings.append(booking)
        booking.print_booking_slip()

    def run(self):
        while True:
            print("********* Package Module – Kumbh Mela 2025 *********")
            print("1. Show Packages")
            print("2. Book a Package")
            print("3. Exit")
            choice = input("Enter your choice (1/2/3): ")

            if choice == "1":
                self.show_all_packages()
            elif choice == "2":
                self.register_package_booking()
            elif choice == "3":
                print("Exiting Package Module...")
                break
            else:
                print("Invalid choice, please try again.\n")


if __name__ == "__main__":
    system = PackageSystem()
    system.run()
