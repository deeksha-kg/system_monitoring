from django.core.management.base import BaseCommand
from monitoring.models import NginxLog
from monitoring.utils import parse_nginx_log

class Command(BaseCommand):
    help="Parse Nginx access logs"
    def handle(self,*args,**kwargs):
        log_file="sample_nginx.log"
        with open(log_file,'r') as f:
            lines=f.readlines()[-100:]
        count=0
        for line in lines:
            data=parse_nginx_log(line)
            if data:
                NginxLog.objects.create(**data)
                count+=1
        self.stdout.write(f"Inserted {count} nginx log records")
