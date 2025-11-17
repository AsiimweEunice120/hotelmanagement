"""
URL configuration for hotel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

from hotelmanagement import views



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index_view,name='index_page'),
    path('sign_up/',views.sign_up_view,name='sign_up_page'),
    path('accounts/logout/',views.logout_view,name='logout'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('employee/',views.employee_view,name='employee_page'),
    path('guest_service/',views.guest_service_view,name='guest_service_page'),
    path('reservation/',views.reservation_view,name='reservation_page'),
    path('room/',views.room_view,name='room_page'),
    path('add_guest/',views.add_guest_view,name="add_guest_page"),
    path('edit_guest/<int:guest_id>/',views.edit_guest_view,name="edit_guest_page"),
    path('delete_guest/<int:guest_id>/',views.delete_guest_view,name="delete_guest_page"),
    path('add_employees/',views.add_employee_view,name="add_employee_page"),
    path('edit_employee/<int:employee_id>/',views.edit_employee_view,name="edit_employee_page"),
    path('delete_employee/<int:employee_id>/',views.delete_employee_view,name="delete_employee_page"),
    path('add_reservation/',views.add_reservation_view,name="add_reservation_page"),
    path('edit_reservation/<int:reservation_id>/',views.edit_reservation_view,name="edit_reservation_page"),
    path('delete_reservation/<int:reservation_id>/',views.delete_reservation_view,name="delete_reservation_page"),
    path('add_room/',views.add_room_view,name="add_room_page"),
    path('edit_room/<int:room_id>/',views.edit_room_view,name="edit_room_page"),
    path('delete_room/<int:room_id>/',views.delete_room_view,name="delete_room_page"),
    path('add_payment/',views.add_payment_view,name="add_payment_page"),
    path('edit_payment/<int:payment_id>/',views.edit_payment_view,name="edit_payment_page"),
    path('delete_payment/<int:payment_id>/',views.delete_payment_view,name="delete_payment_page"),
    path('add_service/',views.add_service_view,name="add_service_page"),
    path('edit_service/<int:service_id>/',views.edit_service_view,name="edit_service_page"),
    path('delete_service/<int:service_id>/',views.delete_service_view,name="delete_service_page"),
    path('add_guest_service/',views.add_guest_service_view,name="add_guest_service_page"),
    path('edit_guest_service/<int:guest_service_id>/',views.edit_guest_service_view,name="edit_guest_service_page"),
    path('delete_guest_service/<int:guest_service_id>/',views.delete_guest_service_view,name="delete_guest_service_page"),
]
