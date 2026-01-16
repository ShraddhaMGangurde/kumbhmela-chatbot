class HotelRoom:
    # Room prices
    PRICES = {
        1: ("AC Room", 2000),
        2: ("Non-AC Room", 1000),
        3: ("Deluxe Room", 3000),
        4: ("Suite Room", 5000)
    }

    def __init__(self, room_choice, days):
        if room_choice in HotelRoom.PRICES:
            self.room_type, self.price = HotelRoom.PRICES[room_choice]
        else:
            print("Invalid choice! Defaulting to Non-AC Room.")
            self.room_type, self.price = HotelRoom.PRICES[2]

        self.days = days
        self.total_cost = self.calculate_cost()

    def calculate_cost(self):
        return self.price * self.days


class HotelRegistration:
    def __init__(self):
        print("Welcome to Hotel Registration System 🏨")
        self.name = input("Enter your name: ")
        self.age = int(input("Enter your age: "))
        self.days = int(input("Enter number of days you want to stay: "))

        self.room_choice = self.select_room()
        self.room = HotelRoom(self.room_choice, self.days)

    def select_room(self):
        print("\nRoom Types Available:")
        print("1. AC Room - ₹2000 per day")
        print("2. Non-AC Room - ₹1000 per day")
        print("3. Deluxe Room - ₹3000 per day")
        print("4. Suite Room - ₹5000 per day")
        return int(input("Enter your choice (1-4): "))

    def print_details(self):
        print("\n--- Registration Details ---")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Room Type: {self.room.room_type}")
        print(f"Days of Stay: {self.days}")
        print(f"Total Cost: ₹{self.room.total_cost}")
        print("Thank you for registering! ✅")


# Run the program
hotel = HotelRegistration()
hotel.print_details()