from rest_framework import serializers
from .models import CareerResource
class CareerResourceSerializer(serializers.ModelSerializer):
 class Meta:model=CareerResource;fields='__all__'
