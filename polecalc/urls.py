from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/projects/', permanent=False)),
    path('projects/', include('projects.urls')),
    path('materials/', include('materials.urls')),
    path('specification/', include('specification.urls')),
]