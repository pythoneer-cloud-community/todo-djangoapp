from django.urls import path
from .views import todo_index_view

urlpatterns = [
    path('', todo_index_view, name='todo_index')
]