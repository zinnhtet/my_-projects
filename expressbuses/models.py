from django.db import models

# Create your models here.

class City(models.Model):
    name = models.CharField(max_length=64)
    country = models.CharField(max_length=64)

    def __str__(self):
        return f"({self.name} / {self.country})"
    
class Bus(models.Model):
    bus_name = models.CharField(max_length=64)
    total_seat = models.IntegerField()

    def __str__(self):
        return f"{self.bus_name} with {self.total_seat} seats"
    
class Route(models.Model):
    origin = models.ForeignKey(City, on_delete=models.PROTECT, related_name='departures')
    destination = models.ForeignKey(City, on_delete=models.PROTECT, related_name='arrivals')
    duration = models.DurationField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    departure_time = models.TimeField()
    bus = models.ForeignKey(Bus, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.origin} to {self.destination}"
    
class Seat(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    seat_number = models.CharField(max_length=5)
    is_booked = models.BooleanField(default=False)
                                   
    def __str__(self):
        return f"Seat {self.seat_number} on {self.route} - {'Booked' if self.is_booked else 'Available'}"

class Passenger(models.Model):
    first_name = models.CharField(max_length=64)
    last_name = models.CharField(max_length=64)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128) 
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Booking(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]
    passenger = models.ForeignKey(Passenger, on_delete=models.CASCADE)
    route = models.ForeignKey(Route, on_delete=models.PROTECT)
    seat = models.ForeignKey(Seat, on_delete=models.PROTECT)
    travel_date = models.DateField() 
    booking_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Booking for {self.passenger} on {self.route} - Seat {self.seat.seat_number}"