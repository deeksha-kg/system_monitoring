# serializers belong to the translator layer they will convert the model data to the json form and vice versa 
from rest_framework import serializers
from .models import Metric,Alert,RequestMetric

class MetricSerializer(serializers.ModelSerializer):
    class Meta:
        model=Metric
        fields='__all__'

class AlertSerializer(serializers.ModelSerializer):
    class Meta:
        model=Alert
        fields='__all__'

class RequestMetricSerializer(serializers.ModelSerializer):
    class Meta:
        model=RequestMetric
        fields='__all__'