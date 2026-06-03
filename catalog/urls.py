from django.urls import path
from . import views

urlpatterns = [
    path('', views.yarn_list, name='yarn_list'),
    path('product/<int:pk>/', views.yarn_detail, name='yarn_detail'),
]