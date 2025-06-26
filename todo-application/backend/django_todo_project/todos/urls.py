from django.urls import path
from .views import get_todos, create_todo

urlpatterns = [
    path('todos/', get_todos, name='get_todos'),
    path('todos/create', create_todo, name='create_todo'),
]