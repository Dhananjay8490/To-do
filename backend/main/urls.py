from django.urls import path
from main import views


urlpatterns = [
    path('create-todo/', views.createTodo),
    path('retrive-todo/', views.retriveTodo),
    path('delete-todo/', views.deleteTodo),
    path('update-todo/', views.updateTodo),
]