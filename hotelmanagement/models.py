from django.db import models
from django.db.models import Sum, F # Import Sum for aggregation later if needed
from datetime import timedelta # Needed for date/time calculation logic


class Guest(models.Model):
    guest_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    nationality = models.CharField(max_length=50)
    email = models.EmailField(max_length=25, blank=True, null=True)
    total_bill = models.DecimalField(max_digits=10, decimal_places=2, default=0.00) 

    @property 
    def total_bill(self):
        # Calculation for total bill needs to fetch data from related models
        
        # 1. Get room charges (assuming the guest has one active reservation)
        room_charge = 0
        try:
            latest_reservation = self.reservation_set.latest('date_reserved')
            # Use the calculated days and the room's price_per_night
            room_charge = latest_reservation.room_charge_calc 
        except Exception:
             # Handle case where no reservation exists
            room_charge = 0

        # 2. Get service charges from GuestService related objects
        # Note: You should be using the 'rate' from the Service model, 
        # not the redundant 'rate' field in GuestService. I'll use the one in GuestService as you defined it.
        service_charges = self.guestservice_set.aggregate(
            total=Sum(F('quantity') * F('rate'))
        )['total'] or 0.00 # Get the sum, default to 0.00 if no services

        return room_charge + service_charges

    def __str__(self):
        return f"{self.guest_name} ({self.nationality})"

class Employee(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=50)
    contact = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    date_hired = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.position}"


class Room(models.Model):
    ROOM_TYPES = [
        ('SI', 'Single'),
        ('DO', 'Double'),
        ('SU', 'Suite'),
    ]

    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=2, choices=ROOM_TYPES)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Room {self.room_number} ({self.room_type})"


class Reservation(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    date_reserved = models.DateTimeField(auto_now_add=True)
    num_of_guests = models.IntegerField(default=1)

    @property 
    def num_of_days_calc(self):
        # Calculation for number of days
        # The result of date subtraction is a timedelta object
        delta: timedelta = self.check_out - self.check_in 
        return delta.days

    @property
    def room_charge_calc(self):
        # Room charge calculation
        return self.room.price_per_night * self.num_of_days_calc


    def __str__(self):
        return f"Reservation for {self.guest.guest_name} in Room {self.room.room_number}"

class Payment(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)
    method = models.CharField(max_length=30, choices=[
        ('CH', 'Cash'),
        ('CD', 'Card'),
        ('MM', 'Mobile Money')
    ])
    status = models.CharField(max_length=20, choices=[
        ('P', 'Pending'),
        ('C', 'Completed'),
        ('CC', 'Cancelled')
    ], default='Pending')

    def __str__(self):
        return f"Payment of {self.amount} for {self.reservation.guest.guest_name}"


class Service(models.Model):
    service_name = models.CharField(max_length=100)
    rate = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"{self.service_name} - {self.rate} UGX"


class GuestService(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    rate = models.DecimalField(max_digits=8, decimal_places=2)

    @property
    def subtotal(self):
        return self.quantity * self.rate

    def __str__(self):
        return f"{self.guest.guest_name} used {self.service.service_name}"




    



    
