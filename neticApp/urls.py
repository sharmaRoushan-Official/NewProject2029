from django.urls import path 
from neticApp.views import *


urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
]
