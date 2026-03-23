from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Metric,Alert
from .serializers import MetricSerializer,AlertSerializer
from .utils import collect_and_store_metrics

@api_view(['GET'])
def get_metrics(request):
    metrics=Metric.objects.all().order_by('-created_at')
    serializer=MetricSerializer(metrics,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def collect_metrics_view(request):
    metric=collect_and_store_metrics()
    serializer=MetricSerializer(metric)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_alerts(request):
    alerts=Alert.objects.all().order_by('-created_at')
    serializer=AlertSerializer(alerts,many=True)
    return Response(serializer.data)
