from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    
    ROLE_CHOICES = [
        ('patient' , 'Patient'),
        ('doctor' , 'Doctor'),
        ('admin' , 'Admin_bigboss'),
    ] 
    
    
    role = models.CharField(max_length=10 , choices=ROLE_CHOICES , default = 'patient')
    phone = models.IntegerField(max_length=15 , blank=True)
    dob = models.DateField(null=True , blank=True)
    
    
class PatientProfile(models.Model):
    
    user = models.OneToOneField(User , on_delete=models.CASCADE , related_name='patient_profile')
    blood_group = models.CharField(max_length=5 , blank= True )
    address = models.TextField(blank = True)
    emergency_contact = models.IntegerField(blank=True , max_length=15)
    
    
    