from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('predict/', views.predict_heart_disease, name='predict'),
    path('about/', views.about, name='about'),
]
