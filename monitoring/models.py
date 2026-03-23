from django.db import models

class Metric(models.Model):
    cpu=models.FloatField()
    memory=models.FloatField()
    disk=models.FloatField()
    created_at=models.DateTimeField(auto_now_add=True)#It automatically sets the field to the current date & time when the object is created, updates are not possible on this field

    def __str__(self):#is a special method that defines how your model object is displayed as a string.
        return f"CPU: {self.cpu}, Memory: {self.memory}, Disk: {self.disk}"
    
    # this is the data layer 
    # later on the collector writes to this , the api reads from this and the alrets depend on this 
    # this becomes the time series data store 
    
class Alert(models.Model):
    message=models.CharField(max_length=255)
    cpu=models.FloatField(null=True,blank=True)
    memory=models.FloatField(null=True,blank=True)
    disk=models.FloatField(null=True,blank=True)
    is_resolved=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    resolved_at=models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return self.message

    