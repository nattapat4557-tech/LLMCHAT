from django.urls import path
from . import views

urlpatterns = [
    path('', views.chatbot, name='chatbot'),
    path('login/', views.login, name='login'),
    path('login',  views.login),
    path('register/', views.register, name='register'),
    path('register',  views.register),
    path('logout/', views.logout, name='logout'),
    path('logout',  views.logout),
]
