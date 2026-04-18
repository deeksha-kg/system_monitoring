from django.core.management.base import BaseCommand
from monitoring.models import Metric
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help="Cleanup old overall instance metrics"
    def handle(self,*args,**kwargs):
        cutoff=timezone.now()-timedelta(days=2)
        deleted,_=Metric.objects.filter(created_at__lt=cutoff).delete()

        self.stdout.write(f"Deleted {deleted}  instance metric records at {timezone.now()}")
