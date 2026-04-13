from django.urls import path
from . import views

urlpatterns = [
    path('', views.project_list, name='project_list'),
    path('create/', views.project_create, name='project_create'),
    path('<int:pk>/', views.project_detail, name='project_detail'),
    path('<int:pk>/delete/', views.project_delete, name='project_delete'),
    path('<int:project_pk>/pole-types/create/', views.pole_type_create, name='pole_type_create'),
    path('pole-types/<int:pk>/update/', views.pole_type_update, name='pole_type_update'),
    path('pole-types/<int:pk>/delete/', views.pole_type_delete, name='pole_type_delete'),
]