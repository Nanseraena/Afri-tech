from rest_framework import serializers
from .models import SavedOpportunity,Application,ApplicationActivity
class SavedOpportunitySerializer(serializers.ModelSerializer):
 class Meta:model=SavedOpportunity;fields=['id','opportunity','saved_at'];read_only_fields=['id','saved_at']
class ApplicationActivitySerializer(serializers.ModelSerializer):
 class Meta:model=ApplicationActivity;fields=['id','previous_status','new_status','changed_at']
class ApplicationSerializer(serializers.ModelSerializer):
    activity=ApplicationActivitySerializer(read_only=True,many=True)
    class Meta:
        model=Application
        fields=['id','opportunity','status','date_applied','personal_notes','created_at','updated_at','activity']
        read_only_fields=['id','created_at','updated_at']
    def update(self,instance,data):
        previous=instance.status
        updated=super().update(instance,data)
        if previous!=updated.status:
            ApplicationActivity.objects.create(application=updated,previous_status=previous,new_status=updated.status)
        return updated
