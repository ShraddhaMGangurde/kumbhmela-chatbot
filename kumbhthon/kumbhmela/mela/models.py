from django.db import models


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    gender = models.CharField(max_length=1, choices=[('M', 'Male'),
                                                     ('F', 'Female'),
                                                     ('O', 'Other')])
    age = models.PositiveIntegerField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    aadhar = models.CharField(max_length=12)

    def __str__(self):
        return self.name


class Parking(models.Model):
    VEHICLE_TYPES = [
        ('2W', '2-Wheeler'),
        ('4W', '4-Wheeler'),
        ('HV', 'Heavy Vehicle'),
    ]

    name = models.CharField(max_length=100)
    vehicle_no = models.CharField(max_length=20)
    mobile_no = models.CharField(max_length=15)
    vehicle_type = models.CharField(max_length=2, choices=VEHICLE_TYPES)
    hours = models.PositiveIntegerField()

    CHARGE_2W = 20
    CHARGE_4W = 40
    CHARGE_HV = 60

    @property
    def charge_per_hour(self):
        if self.vehicle_type == '2W':
            return self.CHARGE_2W
        elif self.vehicle_type == '4W':
            return self.CHARGE_4W
        elif self.vehicle_type == 'HV':
            return self.CHARGE_HV
        return 0

    @property
    def total_amount(self):
        return self.charge_per_hour * self.hours


class Package(models.Model):
    code = models.CharField(max_length=2, unique=True)
    name = models.CharField(max_length=50)
    duration_days = models.PositiveIntegerField()
    stay_type = models.CharField(max_length=100)
    meals = models.CharField(max_length=200)
    transport = models.CharField(max_length=200)
    darshan_type = models.CharField(max_length=200)
    price_per_person = models.PositiveIntegerField()
    itinerary = models.TextField()

    def __str__(self):
        return f"{self.name} ({self.code})"


class PackageBooking(models.Model):
    customer_name = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    package = models.ForeignKey(Package, on_delete=models.CASCADE)
    no_of_people = models.PositiveIntegerField()
    start_date = models.DateField()

    agent = models.ForeignKey("Agent", on_delete=models.SET_NULL, null=True, blank=True)

    @property
    def total_amount(self):
        return self.no_of_people * self.package.price_per_person

class ParkingAllotment(models.Model):
    VEHICLE_TYPES = [
        ('2W', '2-Wheeler'),
        ('4W', '4-Wheeler'),
        ('HV', 'Heavy Vehicle'),
    ]

    name = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    vehicle_no = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=2, choices=VEHICLE_TYPES)

    location = models.CharField(max_length=100)
    lane_no = models.CharField(max_length=20)
    place_no = models.CharField(max_length=20)
    hours = models.PositiveIntegerField()

    CHARGE_2W = 20
    CHARGE_4W = 40
    CHARGE_HV = 60

    @property
    def charge_per_hour(self):
        if self.vehicle_type == '2W':
            return self.CHARGE_2W
        elif self.vehicle_type == '4W':
            return self.CHARGE_4W
        elif self.vehicle_type == 'HV':
            return self.CHARGE_HV
        return 0

    @property
    def total_amount(self):
        return self.charge_per_hour * self.hours


class HotelRegistration(models.Model):
    ROOM_TYPES = [
        ('AC', 'AC Room'),
        ('NAC', 'Non-AC Room'),
        ('DLX', 'Deluxe Room'),
        ('STE', 'Suite Room'),
    ]

    ROOM_PRICES = {
        'AC': 2000,
        'NAC': 1000,
        'DLX': 3000,
        'STE': 5000,
    }

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    room_type = models.CharField(max_length=3, choices=ROOM_TYPES)
    days = models.PositiveIntegerField()

    @property
    def price_per_day(self):
        return self.ROOM_PRICES.get(self.room_type, 0)

    @property
    def total_cost(self):
        return self.price_per_day * self.days


class Agent(models.Model):
    agent_id = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    location = models.CharField(max_length=100)
    commission_rate = models.FloatField()

    def __str__(self):
        return f"{self.agent_id} - {self.name}"


class Business(models.Model):
    business_id = models.CharField(max_length=10, unique=True)
    shop_no = models.CharField(max_length=10)
    lane_no = models.CharField(max_length=10)
    area = models.CharField(max_length=100)
    business_name = models.CharField(max_length=100)
    owner_name = models.CharField(max_length=100)
    business_type = models.CharField(max_length=100)
    license_no = models.CharField(max_length=50)
    contact_no = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.business_id} - {self.business_name}"


