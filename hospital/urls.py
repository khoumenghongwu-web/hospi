from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # ---- Auth ----
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # ---- Dashboard ----
    path('', views.dashboard, name='dashboard'),

    # ---- Patient ----
    path('patients/', views.patient_list, name='patient_list'),
    path('patients/add/', views.patient_form_view, name='patient_add'),
    path('patients/<int:pk>/edit/', views.patient_form_view, name='patient_edit'),
    path('patients/<int:pk>/delete/', views.patient_delete, name='patient_delete'),

    # ---- Doctor ----
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/add/', views.doctor_form_view, name='doctor_add'),
    path('doctors/<int:pk>/edit/', views.doctor_form_view, name='doctor_edit'),
    path('doctors/<int:pk>/delete/', views.doctor_delete, name='doctor_delete'),

    # ---- Appointment ----
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/add/', views.appointment_form_view, name='appointment_add'),
    path('appointments/<int:pk>/edit/', views.appointment_form_view, name='appointment_edit'),
    path('appointments/<int:pk>/delete/', views.appointment_delete, name='appointment_delete'),

    # ---- Drug ----
    path('drugs/', views.drug_list, name='drug_list'),
    path('drugs/add/', views.drug_form_view, name='drug_add'),
    path('drugs/<int:pk>/edit/', views.drug_form_view, name='drug_edit'),
    path('drugs/<int:pk>/delete/', views.drug_delete, name='drug_delete'),

    # ---- Prescription ----
    path('prescriptions/', views.prescription_list, name='prescription_list'),
    path('prescriptions/add/', views.prescription_form_view, name='prescription_add'),
    path('prescriptions/<int:pk>/edit/', views.prescription_form_view, name='prescription_edit'),
    path('prescriptions/<int:pk>/delete/', views.prescription_delete, name='prescription_delete'),
]
