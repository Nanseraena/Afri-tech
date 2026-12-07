from rest_framework import serializers
from .models import User
class ProfileSerializer(serializers.ModelSerializer):
 class Meta:model=User;fields=['id','username','first_name','last_name','email','country','education_level','career_stage','preferred_categories'];read_only_fields=['id','username']
