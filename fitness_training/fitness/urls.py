from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view),
    path('trainees/', views.get_trainees),
    path('instructions/', views.post_instruction),
    path('login/', views.login),
    path('register/', views.register),
]
