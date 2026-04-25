from django.contrib import admin
from django.urls import path,include
from .views import *
urlpatterns = [
    path('',create_task),
    path('delete/<int:id>/',delete_task,name='delete_task'),
    path('toggle/<int:id>/',toggle_task,name='toggle_task'),
]
