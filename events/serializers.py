from rest_framework import serializers
from .models import Eventmodel
class EventmodelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Eventmodel
        fields = '__all__'
