from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

from hotelmanagement.models import Guest,Employee,Reservation,Room,Service,Payment,GuestService
from hotelmanagement.forms import GuestForm,EmployeeForm,RoomForm,ReservationForm,PaymentForm,ServiceForm,GuestServiceForm

# Create your views here.
@login_required
def index_view(request):
    return render(request,'index.html')


def employee_view(request):
    return render(request,'employee.html')

def guest_service_view(request):
    return render(request,'guest_service.html')


def reservation_view(request):
    return render(request,'reservation.html')

def room_view(request):
    return render(request,'room.html')

@login_required
def add_guest_view(request):
    message =''
    if request.method =="POST":
        guest_form = GuestForm(request.POST)
        
        if guest_form.is_valid():
            guest_form.save()
            message="Guest Added Successfully"
            
    else:
        guest_form = GuestForm()  
        
    guests = Guest.objects.all()   
        
    context = {
        'form':guest_form,
        'message':message,
        'guests':guests
    }  
    
    return render(request,"add_guest.html",context)            
    
def edit_guest_view(request,guest_id):
    message=''
    guest=Guest.objects.get(id=guest_id)
    
    if request.method=="POST":
        guest_form=GuestForm(request.POST,instance=guest)
        
        if guest_form.is_valid():
            guest_form.save()
            message="Guest Added Successfully!"
            return redirect(add_guest_view)
            
        else:
            message="Form has Invalid data"    
            
    else:
        guest_form = GuestForm(instance=guest)
        
        context = {
        'form':guest_form,
        'employee':guest,
        'message':message,
    }     
    
    return render(request,'edit_employees.html',context)
    
    


def delete_guest_view(request,guest_id)   :
    guest = Guest.objects.get(id=guest_id) 
    
    guest.delete() 
    
    return redirect(add_guest_view)
    

     
     
def add_employee_view(request):
    message =''
    if request.method =="POST":
        employee_form = EmployeeForm(request.POST)
        
        if employee_form.is_valid():
            employee_form.save()
            message="Employee Added Successfully"
            
    else:
        employee_form = EmployeeForm()  
        
    employees = Employee.objects.all()   
        
    context = {
        'form':employee_form,
        'message':message,
        'employees':employees,
    }  
    
    return render(request,"add_employee.html",context)            
    
def edit_employee_view(request,employee_id):
    message=''
    employee = Employee.objects.get(id=employee_id)
    
    if request.method=="POST":
        employee_form=EmployeeForm(request.POST,instance=employee)
        
        if employee_form.is_valid():
            employee_form.save()
            message="Changes saved successfully!"
            
            return redirect(add_employee_view)
        else:
            message="Form has Invalid data"    
            
    else:
        employee_form = EmployeeForm(instance=employee)
        
    context = {
        'form':employee_form,
        'employee':employee,
        'message':message,
    }     
    
    return render(request,'edit_employees.html',context)


def delete_employee_view(request,employee_id)   :
    employee = Employee.objects.get(id=employee_id) 
    
    employee.delete() 
    
    return redirect(add_employee_view)
    


def add_room_view(request):
    message =''
    if request.method =="POST":
        room_form = RoomForm(request.POST)
        
        if room_form.is_valid():
            room_form.save()
            message="Room Added Successfully"
            
            
    else:
        room_form = RoomForm()  
        
    rooms = Room.objects.all()   
        
    context = {
        'form':room_form,
        'message':message,
        'rooms':rooms
    }  
    
    return render(request,"add_room.html",context)            
    
def edit_room_view(request,room_id):
    message=''
    room=Room.objects.get(id=room_id)
    
    if request.method=="POST":
        room_form=RoomForm(request.POST,instance=room)
        
        if room_form.is_valid():
            room_form.save()
            message="Changes saved successfully!"
            
            return redirect(add_room_view)
        else:
            message="Form has Invalid data"    
            
    else:
        room_form = RoomForm(instance=room)
        
    context = {
        'form':room_form,
        'room':room,
        'message':message,
    }     
    
    return render(request,'edit_room.html',context)


def delete_room_view(request,room_id)   :
    room = Room.objects.get(id=room_id) 
    
    room.delete() 
    
    return redirect(add_room_view)
     
  
def add_service_view(request):
    message =''
    if request.method =="POST":
        service_form = ServiceForm(request.POST)
        
        if service_form.is_valid():
            service_form.save()
            message="Service Added Successfully"
            
    else:
        service_form = ServiceForm()  
        
    services = Service.objects.all()   
        
    context = {
        'form':service_form,
        'message':message,
        'services':services
    }  
    
    return render(request,"add_service.html",context)            
    
def edit_service_view(request,service_id):
    message=''
    service=Service.objects.get(id=service_id)
    
    if request.method=="POST":
        service_form=ServiceForm(request.POST,instance=service)
        
        if service_form.is_valid():
            service_form.save()
            message="Changes saved successfully!"
            
            return redirect(add_service_view)
        else:
            message="Form has Invalid data"    
            
    else:
        service_form =  ServiceForm(instance=service)
        
    context = {
        'form':service_form,
        'service':service,
        'message':message,
    }     
    
    return render(request,'edit_service.html',context)


def delete_service_view(request,service_id)   :
    service= Service.objects.get(id=service_id) 
    
    service.delete() 
    
    return redirect(add_service_view)    




def add_payment_view(request):
    message =''
    if request.method =="POST":
        payment_form = PaymentForm(request.POST)
        
        if payment_form.is_valid():
            payment_form.save()
            message="Payment Added Successfully"
            
    else:
        payment_form = PaymentForm()  
        
    payments = Payment.objects.all()   
        
    context = {
        'form':payment_form,
        'message':message,
        'payments':payments
    }  
    
    return render(request,"add_payment.html",context)            
    
def edit_payment_view(request,payment_id):
    message=''
    payment=Payment.objects.get(id=payment_id)
    
    if request.method=="POST":
        payment_form=PaymentForm(request.POST,instance=payment)
        
        if payment_form.is_valid():
            payment_form.save()
            message="Changes saved successfully!"
            return redirect(add_payment_view)
        else:
            message="Form has Invalid data"    
            
    else:
        payment_form =  PaymentForm(instance=payment)
        
    context = {
        'form':payment_form,
        'payment':payment,
        'message':message,
    }     
    
    return render(request,'edit_payment.html',context)


def delete_payment_view(request,payment_id)   :
    payment = Payment.objects.get(id=payment_id) 
    
    payment.delete() 
    
    return redirect(add_payment_view)
          
          
          
def add_guest_service_view(request):
    message =''
    if request.method =="POST":
        guest_service_form = GuestServiceForm(request.POST)
        
        if guest_service_form.is_valid():
            guest_service_form.save()
            message="Guest Service Added Successfully"
            
    else:
        guest_service_form = GuestServiceForm()  
        
    guest_services = GuestService.objects.all()   
        
    context = {
        'form':guest_service_form,
        'message':message,
        'guest_services':guest_services
    }  
    
    return render(request,"add_guest_service.html",context)            
    
def edit_guest_service_view(request,guest_service_id):
    message=''
    guest_service=GuestService.objects.get(id=guest_service_id)
    
    if request.method=="POST":
        guest_service_form=GuestServiceForm(request.POST,instance=guest_service)
        
        if guest_service_form.is_valid():
            guest_service_form.save()
            message="Changes saved successfully!"
            
            return redirect(add_guest_service_view)
            
        else:
            message="Form has Invalid data"    
            
    else:
        guest_service_form = GuestServiceForm(instance=guest_service)
        
    context = {
        'form':guest_service_form,
        'guest_service':guest_service,
        'message':message,
    }     
    
    return render(request,'edit_guest_service.html',context)


def delete_guest_service_view(request,guest_service_id)   :
    guest_service = GuestService.objects.get(id=guest_service_id) 
    
    guest_service.delete() 
    
    return redirect(add_guest_service_view)   

def add_reservation_view(request):
    message =''
    if request.method =="POST":
        reservation_form = ReservationForm(request.POST)
        
        if reservation_form.is_valid():
            reservation_form.save()
            reservation_instance= reservation_form.save()
            
            days_stayed=reservation_instance.num_of_days_calc
            print(f"The guest stayed for {days_stayed} days")
            message="Reservation Added Successfully"
            
            
    else:
        reservation_form = ReservationForm()  
        
    reservations = Reservation.objects.all()   
        
    context = {
        'form':reservation_form,
        'message':message,
        'reservations':reservations
    }  
    
    return render(request,"add_reservation.html",context)            
    
def edit_reservation_view(request,reservation_id):
    message=''
    reservation=Reservation.objects.get(id=reservation_id)
    
    if request.method=="POST":
        reservation_form=ReservationForm(request.POST,instance=reservation)
        
        if reservation_form.is_valid():
            reservation_form.save()
            message="Changes saved successfully!"
            
            return redirect(add_reservation_view)
        else:
            message="Form has Invalid data"    
            
    else:
        reservation_form = ReservationForm(instance=reservation)
        
    context = {
        'form':reservation_form,
        'reservation':reservation,
        'message':message,
    }     
    
    return render(request,'edit_reservation.html',context)

def delete_reservation_view(request,reservation_id)   :
    reservation = Reservation.objects.get(id=reservation_id) 
    
    reservation.delete() 
    
    return redirect(add_reservation_view) 


def sign_up_view(request):

    if request.method =="POST":
        sign_up_form = UserCreationForm(request.POST)
        
        if sign_up_form.is_valid():
            sign_up_form.save()
            message="user created successfully!"
            
        else:
            
            message ="something went wrong"    
    else:
        sign_up_form = UserCreationForm()   
        
    context={
        'form':sign_up_form,

    }    
    
    return render(request,'registration/sign_up.html',context)


def logout_view(request):
    logout(request)
    return redirect("login")