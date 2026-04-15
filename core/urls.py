"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from turtle import home

from django.contrib import admin
from django.urls import path, include
from accounts import views as acc_views
from django.contrib.auth import views as auth_views
from projects import views as proj_views
from django.views.generic import RedirectView
from .views import home,chat_room,settings
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Cette ligne fait la redirection automatique
    path('home/',home, name='home'),
    path('chat_room/<int:project_id>/', chat_room, name='chat_room'),
    path('settings1/', settings, name='settings'),
    path('', RedirectView.as_view(url='/home/'), name='root-redirect'),
    path('register/', acc_views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', acc_views.redirect_dashboard, name='dashboard_redirect'),
    path('dashboard/admin/', acc_views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/member/', acc_views.member_dashboard, name='member_dashboard'),
    path('change-role/<int:user_id>/', acc_views.change_role, name='change_role'),
    path('projects/create/', proj_views.create_project, name='create_project'),
    path('projects/<int:project_id>/add-task/', proj_views.add_task, name='add_task'),
    path('task/<int:task_id>/submit/', views.submit_proof, name='submit_proof'),
# Gestion Projets
    path('projects/list/', proj_views.project_list, name='project_list'),
    path('projects/edit/<int:pk>/', proj_views.edit_project, name='edit_project'),
    path('projects/delete/<int:pk>/', proj_views.delete_project, name='delete_project'),

    # Gestion Tâches
    path('tasks/list/', proj_views.task_list, name='task_list'),
    path('tasks/edit/<int:pk>/', proj_views.edit_task, name='edit_task'),
    path('tasks/delete/<int:pk>/', proj_views.delete_task, name='delete_task'),

]
