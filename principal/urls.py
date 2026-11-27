from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('login/', views.vista_login, name='login'),
    path('panel/', views.panel, name='panel'),
    path('logout/', views.vista_logout, name='logout'),
]