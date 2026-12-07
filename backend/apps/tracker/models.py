from django.conf import settings
from django.db import models
from apps.opportunities.models import Opportunity
class SavedOpportunity(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='saved_opportunities');opportunity=models.ForeignKey(Opportunity,on_delete=models.CASCADE,related_name='saves');saved_at=models.DateTimeField(auto_now_add=True)
 class Meta:constraints=[models.UniqueConstraint(fields=['user','opportunity'],name='one_save_per_user')]
class Application(models.Model):
 class Status(models.TextChoices):NOT_APPLIED='NOT_APPLIED','Not Applied';PREPARING='PREPARING','Preparing';APPLIED='APPLIED','Applied';ASSESSMENT='ASSESSMENT','Assessment';INTERVIEW='INTERVIEW','Interview';OFFER='OFFER','Offer Received';REJECTED='REJECTED','Rejected';WITHDRAWN='WITHDRAWN','Withdrawn'
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='applications');opportunity=models.ForeignKey(Opportunity,on_delete=models.CASCADE);status=models.CharField(max_length=20,choices=Status.choices,default=Status.PREPARING,db_index=True);date_applied=models.DateField(null=True,blank=True);personal_notes=models.TextField(blank=True);created_at=models.DateTimeField(auto_now_add=True);updated_at=models.DateTimeField(auto_now=True)
 class Meta:constraints=[models.UniqueConstraint(fields=['user','opportunity'],name='one_application_per_user')]
class ApplicationActivity(models.Model):
 application=models.ForeignKey(Application,on_delete=models.CASCADE,related_name='activity');previous_status=models.CharField(max_length=20,blank=True);new_status=models.CharField(max_length=20);changed_at=models.DateTimeField(auto_now_add=True)
