from django.db import models
from django.utils import timezone
# Create your models here.
from datetime import date


class Patient(models.Model):
    first_name = models.CharField(
        max_length=20, help_text="Enter Your First Name")
    last_name = models.CharField(
        max_length=20, help_text="Enter Your Last Name")
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_date_of_birth(self):
        return self.date_of_birth

    gender_choices = {
        "Male": "Male",
        "Female": "Female"
    }

    gender = models.CharField(
        max_length=10, choices=gender_choices,)
    phone_no = models.CharField(
        max_length=15, help_text="Enter your Phone Number",)
    email_adress = models.EmailField(
        unique=True, help_text="Your Email Adress Please", default="No-email@gmail.com")
    date_registered = models.DateField(auto_now=True)

    def get_date_registered(self):
        return self.date_registered


class Doctor(models.Model):
    patient = models.ManyToManyField(Patient, through="Appointment")
    first_name = models.CharField(
        max_length=20, help_text="Enter Your First Name")
    last_name = models.CharField(
        max_length=20, help_text="Enter Your Last Name")
    specialisation = models.CharField(max_length=20)
    phone_no = models.CharField(
        max_length=15, help_text="Enter your Phone Number")
    email_adress = models.EmailField(
        unique=True, help_text="Your Email Adress Please")
    years_option = {
        "Junior": "1-3",
        "Mid": "4-10",
        "Senior": "15+",
    }
    years_of_experience = models.CharField(choices=years_option)

    def __str__(self):
        return f"Dr. {self.last_name}"


class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status_option = {
        "Completed": "Completed",
        "Canceled": "Canceled",
        "Scheduled": "Scheduled",
    }
    status = models.CharField(choices=status_option)

    def get_doctor(self):
        return self.doctor

    def get_status(self):
        return self.status

    def set_change_status(self):
        if self.status == "Scheduled":
            self.status = "Completed"

    def get_date(self):
        return self.date

    def __str__(self):
        return f"{self.patient} Appointment"


class MedicalRecord(models.Model):
    diagnosis = models.CharField(help_text="Diagnosis:")
    treatment = models.CharField(help_text="Treatment:")
    prescriptions = models.CharField(help_text="Prescriptions:", blank=True)
    visit_date = models.DateTimeField()


class Department(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    dept_choices = {
        "Cardiology": "Cardiology",
        "Neurology": "Neurology",
        "Gynaecology": "Gynaecology",
    }
    department = models.CharField(choices=dept_choices)


""" 
def patient_for_doctor(doc_first_name, doc_last_name=None):
    if doc_last_name == None:
        search_doctor = Doctor.objects.get(first_name=doc_first_name)
    elif doc_last_name != None:
        search_doctor = Doctor.objects.get(
            first_name=doc_first_name, last_name=doc_last_name)
    doc_appointments = Appointment.objects.filter(doctor=search_doctor)
    return doc_appointments
 """


def all_upcoming_appointments():
    upcoming = []
    for each_appointment in Appointment.objects.all():
        if each_appointment.get_status() == "Scheduled":
            upcoming.append(each_appointment)
    if upcoming == []:
        return "No appointments today"
    else:
        return upcoming.copy()


def more_than_twice():
    today_date = timezone.now().date()
    two_months = today_date-timezone.timedelta(days=60)
    recent_appointments = Appointment.objects.filter(date__gte=two_months)
    patients = []
    unique_patients = set()
    while True:
        for each_appointment in recent_appointments:
            patients.append(each_appointment.patient)
        for each_patient in patients:
            if patients.count(each_patient) >= 2:
                unique_patients.add(each_patient)
        break
    return unique_patients


def most_worked_doctor():
    all_doctor_appointment = []
    max_count = 0
    most_used_doctor = set()
    for each_appointment in Appointment.objects.all():
        z = each_appointment.get_doctor()
        all_doctor_appointment.append(z)
    for each_doc in all_doctor_appointment:
        count = all_doctor_appointment.count(each_doc)
        if count >= max_count:
            max_count = count
    most_used_doctor.add(each_doc)
    return most_used_doctor
