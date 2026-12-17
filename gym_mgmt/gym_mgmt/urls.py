
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='/members/', permanent=False)),

    path('admin/', admin.site.urls),
    path('members/', include('members.urls')),
    path('api/', include('members.api_urls')),
]
