from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User


# ---------------------------------------------------------------------------
# PATIENT
# ---------------------------------------------------------------------------
class Patient(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True)
    blood_group = models.CharField(max_length=5, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


# ---------------------------------------------------------------------------
# DOCTOR
# ---------------------------------------------------------------------------
class Doctor(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    years_of_experience = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} ({self.specialization})"

    @property
    def full_name(self):
        return f"Dr. {self.first_name} {self.last_name}"


# ---------------------------------------------------------------------------
# APPOINTMENT
# ---------------------------------------------------------------------------
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    appointment_date = models.DateTimeField()
    reason = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='SCHEDULED')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-appointment_date']

    def __str__(self):
        return f"{self.patient} with {self.doctor} on {self.appointment_date:%Y-%m-%d %H:%M}"


# ---------------------------------------------------------------------------
# DRUG
# ---------------------------------------------------------------------------
class Drug(models.Model):
    name = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100, blank=True)
    dosage_form = models.CharField(max_length=50, blank=True, help_text="e.g. Tablet, Syrup, Injection")
    strength = models.CharField(max_length=50, blank=True, help_text="e.g. 500mg")
    stock_quantity = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.strength})" if self.strength else self.name


# ---------------------------------------------------------------------------
# PRESCRIPTION
# ---------------------------------------------------------------------------
class Prescription(models.Model):
    appointment = models.ForeignKey(
        Appointment, on_delete=models.CASCADE, related_name='prescriptions',
        null=True, blank=True
    )
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='prescriptions')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='prescriptions')
    drug = models.ForeignKey(Drug, on_delete=models.CASCADE, related_name='prescriptions')
    dosage_instructions = models.CharField(max_length=255, help_text="e.g. 1 tablet twice a day")
    quantity = models.PositiveIntegerField(default=1)
    date_prescribed = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-date_prescribed']

    def __str__(self):
        return f"{self.drug} for {self.patient}"
