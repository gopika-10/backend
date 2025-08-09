from rest_framework import viewsets
from .models import Eventmodel
from .serializers import EventmodelSerializer
class EventmodelViewSet(viewsets.ModelViewSet):
    queryset = Eventmodel.objects.all()
    serializer_class = EventmodelSerializer
# Create your views here.
