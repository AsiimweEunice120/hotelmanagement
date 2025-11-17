from django.forms import ModelForm


from hotelmanagement.models import Guest,Employee,Room,Reservation,Payment,Service,GuestService

class GuestForm(ModelForm):
    class Meta:
        model = Guest
        fields = '__all__'
        
        
class EmployeeForm(ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'
        
        
class RoomForm(ModelForm):
    class Meta:
        model = Room
        fields = '__all__'
        
        
class ReservationForm(ModelForm):
    class Meta:
        model = Reservation
        fields = '__all__'   
        
        
class PaymentForm(ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'
        
class ServiceForm(ModelForm):
    class Meta:
        model = Service
        fields = '__all__'
        
class GuestServiceForm(ModelForm):
    class Meta:
        model = GuestService
        fields = '__all__'
        
        
   
        

        
        
                                                     