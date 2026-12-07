from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Opportunity
from .serializers import OpportunitySerializer
class OpportunityViewSet(ModelViewSet):
 queryset=Opportunity.objects.all();serializer_class=OpportunitySerializer;permission_classes=[IsAuthenticatedOrReadOnly];filterset_fields=['category','funding_type','country','experience_level'];search_fields=['title','organisation','description','category','country'];ordering_fields=['created_at','application_deadline','title']
