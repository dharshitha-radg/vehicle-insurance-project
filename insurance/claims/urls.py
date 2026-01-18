from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-vehicle/', views.add_vehicle, name='add_vehicle'),
    path('raise-claim/<int:vehicle_id>/', views.raise_claim, name='raise_claim'),
    path('logout/', views.user_logout, name='logout'),
]
