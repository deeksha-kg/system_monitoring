# this will be the data source layer and the celery is going to make a call to this 
import psutil
from .models import Metric,Alert
from django.utils import timezone
# def collect_metrics():
#     cpu=psutil.cpu_percent(interval=1)
#     memory=psutil.virtual_memory().percent

#     return {
#         "cpu":cpu,
#         "memory":memory
#     }
# alert logic comes here because it runs when the data is collected 
CPU_THRESHOLD=80
MEMORY_THRESHOLD=90
DISK_THRESHOLD=85
CPU_ALERT = "High CPU usage"
MEMORY_ALERT = "High Memory usage"
DISK_ALERT = "High Disk usage"
def collect_and_store_metrics():
    cpu=psutil.cpu_percent(interval=1)
    memory=psutil.virtual_memory().percent
    disk=psutil.disk_usage('/').percent

    metric=Metric.objects.create(
        cpu=cpu,
        memory=memory,
        disk=disk
    )
    handle_cpu_alert(cpu,memory,disk)
    handle_disk_alert(cpu,memory,disk)
    handle_memory_alert(cpu,memory,disk)
    return metric

def handle_cpu_alert(cpu,memory,disk):
    active_alert=Alert.objects.filter(
        message=CPU_ALERT,
        is_resolved=False
    ).first()
    if cpu> CPU_THRESHOLD:
        if not active_alert:
            Alert.objects.create(
                message=CPU_ALERT,
                cpu=cpu,
                memory=memory,
                disk=disk
            )
    else:
        if active_alert:
            active_alert.is_resolved=True
            active_alert.resolved_at=timezone.now()
            active_alert.save()

def handle_memory_alert(cpu,memory,disk):
    active_alert=Alert.objects.filter(
        message=MEMORY_ALERT,
        is_resolved=False
    ).first()
    if memory> MEMORY_THRESHOLD:
        if not active_alert:
            Alert.objects.create(
                message=MEMORY_ALERT,
                cpu=cpu,
                memory=memory,
                disk=disk
            )
    else:
        if active_alert:
            active_alert.is_resolved=True
            active_alert.resolved_at=timezone.now()
            active_alert.save()

def handle_disk_alert(cpu,memory,disk):
    active_alert=Alert.objects.filter(
        message=DISK_ALERT,
        is_resolved=False
    ).first()
    if disk> DISK_THRESHOLD:
        if not active_alert:
            Alert.objects.create(
                message=DISK_ALERT,
                cpu=cpu,
                memory=memory,
                disk=disk
            )
    else:
        if active_alert:
            active_alert.is_resolved=True
            active_alert.resolved_at=timezone.now()
            active_alert.save()