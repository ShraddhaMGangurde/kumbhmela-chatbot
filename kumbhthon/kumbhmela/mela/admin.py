from django.contrib import admin
from .models import Customer, Parking, Package, HotelRegistration, Agent, Business

admin.site.register(Customer)
admin.site.register(Parking)
admin.site.register(Package)
admin.site.register(HotelRegistration )
admin.site.register(Agent)
admin.site.register(Business)
