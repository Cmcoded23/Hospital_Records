from django.contrib import admin
from .models import Patient, Department, Doctor, Appointment, MedicalRecord
# Register your models here.
admin.site.register(Patient)
admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(Appointment)
admin.site.register(MedicalRecord)
