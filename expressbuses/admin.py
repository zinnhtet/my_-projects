from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import City, Bus, Route, Seat, Passenger, Booking

admin.site.register(City)
admin.site.register(Bus)
admin.site.register(Route)
admin.site.register(Seat)
admin.site.register(Passenger)
admin.site.register(Booking)