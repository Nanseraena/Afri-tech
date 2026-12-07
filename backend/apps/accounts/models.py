from django.contrib.auth.models import AbstractUser
from django.db import models
class User(AbstractUser):
    country=models.CharField(max_length=80,blank=True);education_level=models.CharField(max_length=80,blank=True);career_stage=models.CharField(max_length=80,blank=True);preferred_categories=models.JSONField(default=list,blank=True)
