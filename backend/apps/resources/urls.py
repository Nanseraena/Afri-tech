from rest_framework.routers import DefaultRouter
from .views import CareerResourceViewSet
r=DefaultRouter();r.register('resources',CareerResourceViewSet);urlpatterns=r.urls
