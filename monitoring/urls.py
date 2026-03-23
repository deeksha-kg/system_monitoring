from django.urls import path
from .views import get_metrics,collect_metrics_view,get_alerts

urlpatterns = [
    path('metrics/',get_metrics),
    path('collect/',collect_metrics_view),
    path('alerts/',get_alerts),
]
