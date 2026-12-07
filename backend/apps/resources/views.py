from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import CareerResource
from .serializers import CareerResourceSerializer
class CareerResourceViewSet(ReadOnlyModelViewSet):
 queryset=CareerResource.objects.all();serializer_class=CareerResourceSerializer;permission_classes=[];filterset_fields=['category'];search_fields=['title','description','category']
