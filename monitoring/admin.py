# admin panel is like a back office where the things can be managed without writing any code 
from django.contrib import admin
from .models import Metric,Alert

#make this model manageable from the admin panel
admin.site.register(Metric)
admin.site.register(Alert)