# this will be the data source layer and the celery is going to make a call to this 
import re 
from datetime import datetime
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

def get_process_metrics():
    group_usage={}
    psutil.cpu_percent(interval=1)
    for proc in psutil.process_iter(['pid','name','cpu_percent','memory_percent']):
        try:
            name=proc.info['name']
            cmdline=" ".join(proc.cmdline())#This gives the exact command used to start the process

            if "gunicorn" in cmdline and ".wsgi" in cmdline:
                app_name=cmdline.split(".wsgi")[0].split()[-1]
            
            elif "nginx" in name:
                app_name="nginx"
            
            elif "sqlite3" in cmdline:
                app_name="database"

            else:
                app_name=name if name else "unknown"

            if app_name not in group_usage:
                group_usage[app_name]={
                    "cpu":0,
                    "memory":0,
                    "process_count":0
                }
            
            group_usage[app_name]["cpu"]+=proc.info['cpu_percent']
            group_usage[app_name]["memory"]+=proc.info['memory_percent']
            group_usage[app_name]["process_count"]+=1
        
        except (psutil.NoSuchProcess,psutil.AccessDenied,psutil.ZombieProcess):
            continue
    return [
        {"app": app, **metrics}
        for app, metrics in group_usage.items()
    ]

log_pattern = re.compile(
    r'(?P<ip>\S+) - - \[(?P<time>.*?)\] '
    r'"GET (?P<path>\S+) .*?" '
    r'(?P<status>\d+) (?P<size>\d+) .*?"(?P<agent>.*?)"'
)
def parse_nginx_log(line):
    match=log_pattern.match(line)
    if not match:
        return None
    data=match.groupdict()
    time_str=data['time']
    timestamp=datetime.strptime(time_str.split()[0],"%d/%b/%Y:%H:%M:%S")
    return {
        "ip":data['ip'],
        "path":data['path'],
        "status_code":int(data['status']),
        "response_size":int(data['size']),
        "user_agent":data['agent'],
        "timestamp":timestamp
    }

def collect_network_connection():
    connections=[]
    for conn in psutil.net_connections(kind='inet'):
        if conn.status not in ['ESTABLISHED','LISTEN']:
            continue
        try:
            process=psutil.Process(conn.pid) if conn.pid else None
            process_name=process.name() if process else None
        except:
            process_name=None
        connections.append({
            "local_ip":conn.laddr.ip if conn.laddr else None,
            "local_port":conn.laddr.port if conn.laddr else None,
            "remote_ip": conn.raddr.ip if conn.raddr else None,
            "remote_port":conn.raddr.port if conn.raddr else None,
            "status":conn.status,
            "pid":conn.pid,
            "process_name":process_name
        })
    return connections
    