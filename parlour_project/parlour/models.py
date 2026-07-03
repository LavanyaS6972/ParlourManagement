from django.db import models


# ---------------------------------------------------------------------
# Staff  -> the beauticians / hairdressers working in the parlour
# ---------------------------------------------------------------------
class Staff(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)   # e.g. Hair Stylist
    phone = models.CharField(max_length=15)
    specialization = models.CharField(max_length=150, blank=True)

    def __str__(self):
        # This controls how a Staff object is displayed (e.g. in admin panel)
        return self.name


# ---------------------------------------------------------------------
# Service -> services offered by the parlour, e.g. Haircut, Facial
# ---------------------------------------------------------------------
class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    duration_minutes = models.PositiveIntegerField(help_text="Duration in minutes")
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} (Rs. {self.price})"


# ---------------------------------------------------------------------
# Customer -> people who book appointments
# ---------------------------------------------------------------------
class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=250, blank=True)

    def __str__(self):
        return self.name


# ---------------------------------------------------------------------
# Appointment -> links a Customer + Service + Staff + date/time together
# ---------------------------------------------------------------------
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    # ForeignKey = "many appointments can belong to one customer/staff/service"
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    staff = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True, blank=True)

    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.name} - {self.service.name} on {self.date}"