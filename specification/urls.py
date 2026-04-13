from django.urls import path
from . import views

urlpatterns = [
    path('project/<int:project_pk>/', views.specification_view, name='specification'),
    path('project/<int:project_pk>/export/', views.specification_export_xlsx, name='specification_export'),
]