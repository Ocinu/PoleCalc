from django.urls import path
from . import views

urlpatterns = [
    path('pole-type/<int:pole_type_pk>/', views.material_list, name='material_list'),
    path('pole-type/<int:pole_type_pk>/create/', views.material_create, name='material_create'),
    path('<int:pk>/delete/', views.material_delete, name='material_delete'),
]