from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count

from .models import Patient, Doctor, Appointment, Drug, Prescription
from .forms import PatientForm, DoctorForm, AppointmentForm, DrugForm, PrescriptionForm


# ---------------------------------------------------------------------------
# DASHBOARD
# ---------------------------------------------------------------------------
@login_required
def dashboard(request):
    context = {
        'patient_count': Patient.objects.count(),
        'doctor_count': Doctor.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'drug_count': Drug.objects.count(),
        'prescription_count': Prescription.objects.count(),
        'upcoming_appointments': Appointment.objects.filter(status='SCHEDULED').order_by('appointment_date')[:5],
        'low_stock_drugs': Drug.objects.filter(stock_quantity__lt=20).order_by('stock_quantity')[:5],
        'recent_prescriptions': Prescription.objects.select_related('patient', 'doctor', 'drug').order_by('-date_prescribed')[:5],
    }
    return render(request, 'hospital/dashboard.html', context)


# ---------------------------------------------------------------------------
# Generic helper pattern: list / add / edit / delete for each model
# ---------------------------------------------------------------------------

# ---------------- PATIENT ----------------
@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'hospital/patient_list.html', {'patients': patients})


@login_required
def patient_form_view(request, pk=None):
    patient = get_object_or_404(Patient, pk=pk) if pk else None
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, 'Patient saved successfully.')
            return redirect('patient_list')
    else:
        form = PatientForm(instance=patient)
    return render(request, 'hospital/patient_form.html', {'form': form, 'patient': patient})


@login_required
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == 'POST':
        patient.delete()
        messages.success(request, 'Patient deleted.')
        return redirect('patient_list')
    return render(request, 'hospital/confirm_delete.html', {'object': patient, 'type': 'Patient'})


# ---------------- DOCTOR ----------------
@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'hospital/doctor_list.html', {'doctors': doctors})


@login_required
def doctor_form_view(request, pk=None):
    doctor = get_object_or_404(Doctor, pk=pk) if pk else None
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor saved successfully.')
            return redirect('doctor_list')
    else:
        form = DoctorForm(instance=doctor)
    return render(request, 'hospital/doctor_form.html', {'form': form, 'doctor': doctor})


@login_required
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        doctor.delete()
        messages.success(request, 'Doctor deleted.')
        return redirect('doctor_list')
    return render(request, 'hospital/confirm_delete.html', {'object': doctor, 'type': 'Doctor'})


# ---------------- APPOINTMENT ----------------
@login_required
def appointment_list(request):
    appointments = Appointment.objects.select_related('patient', 'doctor').all()
    return render(request, 'hospital/appointment_list.html', {'appointments': appointments})


@login_required
def appointment_form_view(request, pk=None):
    appointment = get_object_or_404(Appointment, pk=pk) if pk else None
    if request.method == 'POST':
        form = AppointmentForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Appointment saved successfully.')
            return redirect('appointment_list')
    else:
        form = AppointmentForm(instance=appointment)
    return render(request, 'hospital/appointment_form.html', {'form': form, 'appointment': appointment})


@login_required
def appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Appointment deleted.')
        return redirect('appointment_list')
    return render(request, 'hospital/confirm_delete.html', {'object': appointment, 'type': 'Appointment'})


# ---------------- DRUG ----------------
@login_required
def drug_list(request):
    drugs = Drug.objects.all()
    return render(request, 'hospital/drug_list.html', {'drugs': drugs})


@login_required
def drug_form_view(request, pk=None):
    drug = get_object_or_404(Drug, pk=pk) if pk else None
    if request.method == 'POST':
        form = DrugForm(request.POST, instance=drug)
        if form.is_valid():
            form.save()
            messages.success(request, 'Drug saved successfully.')
            return redirect('drug_list')
    else:
        form = DrugForm(instance=drug)
    return render(request, 'hospital/drug_form.html', {'form': form, 'drug': drug})


@login_required
def drug_delete(request, pk):
    drug = get_object_or_404(Drug, pk=pk)
    if request.method == 'POST':
        drug.delete()
        messages.success(request, 'Drug deleted.')
        return redirect('drug_list')
    return render(request, 'hospital/confirm_delete.html', {'object': drug, 'type': 'Drug'})


# ---------------- PRESCRIPTION ----------------
@login_required
def prescription_list(request):
    prescriptions = Prescription.objects.select_related('patient', 'doctor', 'drug').all()
    return render(request, 'hospital/prescription_list.html', {'prescriptions': prescriptions})


@login_required
def prescription_form_view(request, pk=None):
    prescription = get_object_or_404(Prescription, pk=pk) if pk else None
    if request.method == 'POST':
        form = PrescriptionForm(request.POST, instance=prescription)
        if form.is_valid():
            form.save()
            messages.success(request, 'Prescription saved successfully.')
            return redirect('prescription_list')
    else:
        form = PrescriptionForm(instance=prescription)
    return render(request, 'hospital/prescription_form.html', {'form': form, 'prescription': prescription})


@login_required
def prescription_delete(request, pk):
    prescription = get_object_or_404(Prescription, pk=pk)
    if request.method == 'POST':
        prescription.delete()
        messages.success(request, 'Prescription deleted.')
        return redirect('prescription_list')
    return render(request, 'hospital/confirm_delete.html', {'object': prescription, 'type': 'Prescription'})
