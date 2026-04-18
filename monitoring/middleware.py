# middleware is the layer that runs before and after every request/response
import time
from monitoring.models import RequestMetric

class RequestLoggingMiddleware:
    def __init__(self,get_response):
        self.get_response=get_response
    
    def __call__(self,request):
        start_time=time.time()
        try:
            response=self.get_response(request)# receives the response from the views 
        finally:
            duration=time.time() - start_time

        try:
            RequestMetric.objects.create(
                ip=self.get_client_ip(request),
                path=request.path,
                method=request.method,
                status_code=response.status_code,
                duration=duration,# time taken to process the request 
                user_agent=request.META.get('HTTP_USER_AGENT','')
            )
        except Exception as e:
            print("logging error:",e)
        
        return response
    
    def get_client_ip(self,request):
        x_forwarded_for=request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            return x_forwarded_for.split(',')[0]
        return request.META.get('REMOTE_ADDR')