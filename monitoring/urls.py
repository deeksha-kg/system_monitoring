from django.urls import path
from .views import get_metrics,get_alerts,process_metrics,requests_per_minute,error_rate,top_ips,slow_endpoints,requests_24hours
from .views import nginx_requests_per_minute,nginx_top_ips,nginx_top_paths,dashboard
from .views import active_connections,connections_by_process,top_ips_among_active_connections,open_ports,connection_trend,suspicious_ips
urlpatterns = [
    path('overall_metrics/',get_metrics),
    path('alerts/',get_alerts),
    path('process_metrics/',process_metrics),
    path('requests-per-minute/',requests_per_minute),
    path('top-ips/',top_ips),
    path('error-rate/',error_rate),
    path('slow-endpoints/',slow_endpoints),
    path('request_24_hours/',requests_24hours),
    path('nginx_requests_per_minute/',nginx_requests_per_minute),
    path('nginx_top_ips/',nginx_top_ips),
    path('nginx_top_paths/',nginx_top_paths),
    path('active_connections_count/',active_connections),
    path('connections_by_process/',connections_by_process),
    path('top_ips_among_active_connections/',top_ips_among_active_connections),
    path('open_ports/',open_ports),
    path('connection_trend/',connection_trend),
    path('suspicious_ips/',suspicious_ips),
    path('dashboard/', dashboard)

]
