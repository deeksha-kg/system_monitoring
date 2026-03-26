import os
import django
from django.core.management.base import BaseCommand
from monitoring.utils import collect_and_store_metrics


class Command(BaseCommand):
    help="Collect system metrics"

    def handle(self,*args,**kwargs):
        metric=collect_and_store_metrics()
        self.stdout.write(self.style.SUCCESS(f"Collected: {metric}"))# here metric is going to be the string representation of the data so make sure to add all the fields that needs to be printed in the __str__ in the method present in the models section or add it separately over here 
        
