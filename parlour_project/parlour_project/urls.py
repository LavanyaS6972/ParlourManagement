from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Every URL that is not /admin/ is sent to our salon app's urls.py
    path('', include('parlour.urls')),
]