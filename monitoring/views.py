from django.utils import timezone
from django.db.models import Count,Avg
from django.http import JsonResponse
from datetime import timedelta
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Metric,Alert,RequestMetric,NginxLog,NetworkConnection
from .serializers import MetricSerializer,AlertSerializer,RequestMetricSerializer
from .utils import collect_and_store_metrics,get_process_metrics
from django.db.models.functions import TruncMinute
from django.shortcuts import render

@api_view(['GET'])
def get_metrics(request):
    metrics=Metric.objects.all().order_by('-created_at')[:10]
    serializer=MetricSerializer(metrics,many=True)
    return Response(serializer.data)



@api_view(['GET'])
def get_alerts(request):
    alerts=Alert.objects.all().order_by('-created_at')
    serializer=AlertSerializer(alerts,many=True)
    return Response(serializer.data)

@api_view(['GET'])
def process_metrics(request):
    data=get_process_metrics()
    return Response(data)

@api_view(['GET'])
def requests_24hours(request):
    requests=RequestMetric.objects.all().order_by('timestamp')[:10]
    requests_ser=RequestMetricSerializer(requests,many=True)
    return Response(requests_ser.data)

@api_view(['GET'])
def requests_per_minute(request):
    one_min_ago=timezone.now()-timedelta(minutes=1)
    count=RequestMetric.objects.filter(timestamp__gte=one_min_ago).count()
    return Response({
        "requests_per_minute":count
    })

@api_view(['GET'])
def error_rate(request):
    one_min_ago=timezone.now()-timedelta(minutes=1)
    qs=RequestMetric.objects.filter(timestamp__gte=one_min_ago)
    total=qs.count()
    errors=qs.filter(status_code__gte=500).count()
    rate=(errors/total*100) if total > 0 else 0
    return Response({
        "error_rate_percent":rate,
        "total_requests":total,
        "error_count":errors
    })

@api_view(['GET'])
def top_ips(request):
    one_min_ago=timezone.now() - timedelta(minutes=1)
    data=(
        RequestMetric.objects
        .filter(timestamp__gte=one_min_ago)
        .values('ip')
        .annotate(count=Count('id'))
        .order_by('-count')[:5]
    )
    return Response(data)

@api_view(['GET'])
def slow_endpoints(request):
    one_min_ago=timezone.now() - timedelta(minutes=1)
    data=(
        RequestMetric.objects
        .filter(timestamp__gte=one_min_ago)
        .values('path')
        .annotate(avg_duration=Avg('duration'))
        .order_by('-avg_duration')[:5]
    )
    return Response(data)

@api_view(['GET'])
def nginx_requests_per_minute(request):
    one_min_ago=timezone.now()-timedelta(minutes=1)
    count=NginxLog.objects.filter(timestamp__gte=one_min_ago).count()
    return Response({"nginx_requests_per_minute":count})

@api_view(['GET'])
def nginx_top_ips(request):
    one_min_ago=timezone.now()-timedelta(minutes=1)
    data=(
        NginxLog.objects
        .filter(timestamp__gte=one_min_ago)
        .values('ip')
        .annotate(count=Count('id'))
        .order_by('-count')[:5]
    )
    return Response(data)

@api_view(['GET'])
def nginx_top_paths(request):
    one_min_ago=timezone.now()-timedelta(minutes=1)
    data=(
        NginxLog.objects
        .filter(timestamp__gte=one_min_ago)
        .values('path')
        .annotate(count=Count('id'))
        .order_by('-count')[:5]
    )
    return Response(data)

@api_view(['GET'])
def active_connections(request):
    recent_time=timezone.now() - timedelta(minutes=5)
    count=NetworkConnection.objects.filter(
        status='ESTABLISHED',
        timestamp__gte=recent_time
    ).count()
    return JsonResponse({"active_connections":count})

@api_view(['GET'])
def connections_by_process(request):
    recent_time=timezone.now()-timedelta(minutes=5)
    data=(
        NetworkConnection.objects
        .filter(timestamp__gte=recent_time,status='ESTABLISHED')
        .values('process_name')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
    return JsonResponse(list(data),safe=False)

@api_view(['GET'])
def top_ips_among_active_connections(request):
    recent_time=timezone.now()-timedelta(minutes=5)
    data=(
        NetworkConnection.objects
        .filter(timestamp__gte=recent_time,status='ESTABLISHED')
        .values('remote_ip')
        .annotate(count=Count('id'))
        .order_by('-count')[:10]
    )
    return JsonResponse(list(data),safe=False)
#should add an authentication required condition over here 
@api_view(['GET'])
def open_ports(request):
    data=(
        NetworkConnection.objects
        .filter(status='LISTEN')
        .values('local_port','process_name')
        .distinct()
    )
    return JsonResponse(list(data),safe=False)

@api_view(['GET'])
def connection_trend(request):
    recent_time=timezone.now()-timedelta(minutes=30)
    data=(
        NetworkConnection.objects
        .filter(timestamp__gte=recent_time,status='ESTABLISHED')
        .annotate(minute=TruncMinute('timestamp'))
        .values('minute')
        .annotate(count=Count('id'))
        .order_by('minute')
    )
    return JsonResponse(list(data),safe=False)

@api_view(['GET'])
def suspicious_ips(request):
    recent_time=timezone.now()-timedelta(minutes=5)
    threshold=50
    data=(
        NetworkConnection.objects
        .filter(timestamp__gte=recent_time,status='ESTABLISHED')
        .values('remote_ip')
        .annotate(count=Count('id'))
        .filter(count__gt=threshold)
        .order_by('-count')
    )
    return JsonResponse(list(data),safe=False)



def dashboard(request):
    return render(request, 'monitoring/dashboard.html')