from django.contrib import admin



from .models import Employee,GuestService,Reservation,Room,Guest,Service,Payment

class EmployeeAdmin(admin.ModelAdmin):
    list_display=("name","position","contact","email")

admin.site.register(Employee,EmployeeAdmin)



class GuestAdmin(admin.ModelAdmin):
    list_display=("guest_name","contact","gender","nationality","email","total_bill")

admin.site.register(Guest,GuestAdmin)


class ServiceAdmin(admin.ModelAdmin):
    list_display=("service_name","rate")

admin.site.register(Service,ServiceAdmin)


class PaymentAdmin(admin.ModelAdmin):
    list_display=("reservation","amount","payment_date","method")

admin.site.register(Payment,PaymentAdmin)


class GuestServiceAdmin(admin.ModelAdmin):
    list_display=("guest","service","reservation","quantity","rate")

admin.site.register(GuestService,GuestServiceAdmin)


class RerservationAdmin(admin.ModelAdmin):
    list_display=("guest","room","check_in","check_out","date_reserved","num_of_guests")

admin.site.register(Reservation,RerservationAdmin)


class RoomAdmin(admin.ModelAdmin):
    list_display=("room_number","room_type","is_available")

admin.site.register(Room,RoomAdmin)

