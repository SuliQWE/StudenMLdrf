from rest_framework import serializers
from .models import Predict


class StudentPredictSerializer(serializers.ModelSerializer):
    class Meta:
        model = Predict
        fields = '__all__'
