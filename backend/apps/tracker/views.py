from rest_framework.viewsets import ModelViewSet
from .models import SavedOpportunity,Application
from .serializers import SavedOpportunitySerializer,ApplicationSerializer
class OwnerQuerysetMixin:
    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)
class SavedOpportunityViewSet(OwnerQuerysetMixin,ModelViewSet):serializer_class=SavedOpportunitySerializer;queryset=SavedOpportunity.objects.all()
class ApplicationViewSet(OwnerQuerysetMixin,ModelViewSet):
 serializer_class=ApplicationSerializer;queryset=Application.objects.select_related('opportunity');filterset_fields=['status'];search_fields=['opportunity__title','opportunity__organisation'];ordering_fields=['date_applied','created_at','updated_at']
