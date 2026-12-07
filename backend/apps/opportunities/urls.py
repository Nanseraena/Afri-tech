from rest_framework.routers import DefaultRouter
from .views import OpportunityViewSet
r=DefaultRouter();r.register('opportunities',OpportunityViewSet);urlpatterns=r.urls
