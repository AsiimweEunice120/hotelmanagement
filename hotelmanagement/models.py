from django.db import models



class Guest(models.Model):
    guest_name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    nationality = models.CharField(max_length=50)
    email = models.EmailField(max_length=25,blank=True, null=True)
    total_bill = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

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
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Room {self.room_number} ({self.room_type})"




class Reservation(models.Model):
    guest = models.ForeignKey(Guest, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    date_reserved = models.DateTimeField(auto_now_add=True)
    num_of_guests = models.IntegerField(default=1)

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

    def __str__(self):
        return f"{self.guest.guest_name} used {self.service.service_name}"

    
