from django.contrib import admin
from .models import Staff, Service, Customer, Appointment

# Registering a model makes it manageable from the /admin/ panel.
admin.site.register(Staff)
admin.site.register(Service)
admin.site.register(Customer)


# We customise how Appointment looks in the admin list using ModelAdmin.
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('customer', 'service', 'staff', 'date', 'time', 'status')
    list_filter = ('status', 'date')
    search_fields = ('customer__name', 'service__name')