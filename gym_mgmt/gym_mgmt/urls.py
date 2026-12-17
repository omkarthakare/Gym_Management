
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

urlpatterns = [
    path('', lambda request: HttpResponse("Gym Management System is Running!")),

    path('admin/', admin.site.urls),
    path('members/', include('members.urls')),
    path('api/', include('members.api_urls')),
]
