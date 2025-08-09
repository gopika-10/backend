from django.urls import path,include
from rest_framework import routers
from .views import EventmodelViewSet
router=routers.DefaultRouter()
router.register(r'events', EventmodelViewSet)
urlpatterns = [
    path('', include(router.urls)),
]