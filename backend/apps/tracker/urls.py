from rest_framework.routers import DefaultRouter
from .views import SavedOpportunityViewSet,ApplicationViewSet
r=DefaultRouter();r.register('saved-opportunities',SavedOpportunityViewSet,basename='saved-opportunity');r.register('applications',ApplicationViewSet,basename='application');urlpatterns=r.urls
