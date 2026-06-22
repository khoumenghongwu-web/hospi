from django.contrib import admin
from .models import Patient, Doctor, Appointment, Drug, Prescription


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'gender', 'phone', 'email')
    search_fields = ('first_name', 'last_name', 'phone', 'email')


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'specialization', 'phone')
    search_fields = ('first_name', 'last_name', 'specialization')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment_date', 'status')
    list_filter = ('status',)


@admin.register(Drug)
class DrugAdmin(admin.ModelAdmin):
    list_display = ('name', 'manufacturer', 'strength', 'stock_quantity', 'price')
    search_fields = ('name', 'manufacturer')


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'drug', 'quantity', 'date_prescribed')
