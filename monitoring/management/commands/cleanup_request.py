from django.core.management.base import BaseCommand
from monitoring.models import RequestMetric
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help="Cleanup old request metrics"
    def handle(self,*args,**kwargs):
        cutoff=timezone.now()-timedelta(minutes=5)
        deleted,_=RequestMetric.objects.filter(timestamp__lt=cutoff).delete()

        self.stdout.write(f"Deleted {deleted} records")
