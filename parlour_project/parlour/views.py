from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Service, Appointment, Customer
from .forms import CustomerForm, AppointmentForm


def home(request):
    # Show all services on the home page
    services = Service.objects.all()
    return render(request, 'parlour/home.html', {'services': services})


def register_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Customer registered successfully!')
            return redirect('book_appointment')
    else:
        form = CustomerForm()
    return render(request, 'parlour/register.html', {'form': form})


def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment booked successfully!')
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'parlour/book_appointment.html', {'form': form})


def appointment_list(request):
    # order_by('-date') shows the newest appointments first
    appointments = Appointment.objects.all().order_by('-date', '-time')
    return render(request, 'parlour/appointment_list.html', {'appointments': appointments})


def cancel_appointment(request, pk):
    # get_object_or_404 fetches the record or shows a 404 error page
    appointment = get_object_or_404(Appointment, pk=pk)
    appointment.status = 'cancelled'
    appointment.save()
    messages.info(request, 'Appointment cancelled.')
    return redirect('appointment_list')