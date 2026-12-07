from django.db import models
class CareerResource(models.Model):
 title=models.CharField(max_length=200);description=models.TextField();category=models.CharField(max_length=80,db_index=True);resource_url=models.URLField();resource_type=models.CharField(max_length=50);created_at=models.DateTimeField(auto_now_add=True)
