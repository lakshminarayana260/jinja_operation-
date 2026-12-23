from django.urls import path

from app1 import views

app_name='app1'

urlpatterns=[
    path('specific_temp/',views.specific_temp,name='specific_temp'),
]