from django import forms
from .models import Patient, Doctor, Appointment, Drug, Prescription


class DateInput(forms.DateInput):
    input_type = 'date'


class DateTimeInput(forms.DateTimeInput):
    input_type = 'datetime-local'


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'date_of_birth', 'gender',
                  'phone', 'email', 'address', 'blood_group']
        widgets = {
            'date_of_birth': DateInput(),
        }


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['first_name', 'last_name', 'specialization', 'phone',
                  'email', 'years_of_experience']


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'appointment_date', 'reason', 'status']
        widgets = {
            'appointment_date': DateTimeInput(),
        }


class DrugForm(forms.ModelForm):
    class Meta:
        model = Drug
        fields = ['name', 'manufacturer', 'dosage_form', 'strength',
                  'stock_quantity', 'price']


class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['appointment', 'patient', 'doctor', 'drug',
                  'dosage_instructions', 'quantity']
