from django.urls import path
from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('project/<int:project_id>/add/', views.create_task, name='create_task'),
    path('<int:task_id>/submit-proof/', views.submit_proof, name='submit_proof'),
]