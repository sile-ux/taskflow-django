from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from accounts import admin
from .models import Task
from .forms import TaskCreateForm, TaskProofForm
from projects.models import Project


@login_required
def create_task(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    # Vérification : Seul le chef de projet peut ajouter des tâches
    if admin != request.user:
        messages.error(request, "Accès refusé. Vous n'êtes pas le chef de ce projet.")
        return redirect('projects:detail', pk=project.name)

    if request.method == 'POST':
        form = TaskCreateForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()
            messages.success(request, "Tâche créée avec succès.")
            return redirect('projects:detail', pk=project.name)
    else:
        form = TaskCreateForm()

    return render(request, 'tasks/task_form.html', {'form': form, 'project': project})


@login_required
def submit_proof(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    # Vérification : Seul le membre assigné peut envoyer la preuve
    if task.assigned_to != request.user:
        messages.error(request, "Cette tâche ne vous est pas assignée.")
        return redirect('tasks:task_list')

    if request.method == 'POST':
        form = TaskProofForm(request.POST, request.FILES, instance=task)
        if form.is_valid():
            proof = form.save(commit=False)
            proof.status = 'DONE'  # Marquer comme terminé automatiquement
            proof.save()
            messages.success(request, "Preuve envoyée, tâche terminée !")
            return redirect('tasks:task_list')
    else:
        form = TaskProofForm(instance=task)

    return render(request, 'tasks/submit_proof.html', {'form': form, 'task': task})


@login_required
def task_list(request):
    # Les membres voient leurs tâches, les admins voient tout
    if request.user.role == 'ADMIN':
        tasks = Task.objects.all().order_by('-created_at')
    else:
        tasks = Task.objects.filter(assigned_to=request.user).order_by('-due_date')
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

# Create your views here.
