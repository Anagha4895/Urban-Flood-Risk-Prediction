from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('predictions/', views.predictions, name='predictions'),
    path('history/', views.prediction_history, name='history'
),
]