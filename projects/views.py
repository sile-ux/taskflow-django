from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from tasks.models import Task
from .forms import ProjectForm, TaskCreateForm
from .models import Project


@login_required
def create_project(request):
    if request.user.role != 'ADMIN':
        return redirect('member_dashboard')

    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()
            messages.success(request, f"Le projet '{project.name}' a été créé !")
            return redirect('admin_dashboard')
    else:
        form = ProjectForm()
    return render(request, 'projects/create_project.html', {'form': form})

@login_required
def add_task(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user.role != 'ADMIN':
        return redirect('member_dashboard')

    if request.method == 'POST':
        form = TaskCreateForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project  # On lie la tâche au projet actuel
            task.save()
            messages.success(request, f"Tâche '{task.title}' assignée à {task.assigned_to.username}")
            return redirect('admin_dashboard')
    else:
        form = TaskCreateForm()

    return render(request, 'projects/add_task.html', {
        'form': form,
        'project': project
    })

def project_list(request):
    query = request.GET.get('search')
    if query:
        # Recherche si le nom contient le mot clé (insensible à la casse)
        projects = Project.objects.filter(name__icontains=query)
    else:
        projects = Project.objects.all()
    return render(request, 'projects/project_list.html', {'projects': projects, 'search_query': query})

# Modifier un projet
def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        project.name = request.POST.get('name')
        project.description = request.POST.get('description')
        project.save()
        messages.success(request, "Projet mis à jour !")
        return redirect('project_list')
    return render(request, 'projects/edit_project.html', {'project': project})

# Supprimer un projet

def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        messages.error(request, f"La tâche '{task.title}' a été supprimée.")
        return redirect('task_list')
    return render(request, 'projects/delete_confirm.html', {'obj': task, 'type': 'la tâche'})

def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == "POST":
        project.delete()
        messages.error(request, f"Le projet '{project.name}' a été supprimé.")
        return redirect('project_list')
    return render(request, 'projects/delete_confirm.html', {'obj': project, 'type': 'le projet'})


def task_list(request):
    query = request.GET.get('search')
    tasks = Task.objects.select_related('project', 'assigned_to').all()

    if query:
        # Recherche dans le titre de la tâche OU le nom de l'utilisateur assigné
        tasks = tasks.filter(
            Q(title__icontains=query) |
            Q(assigned_to__username__icontains=query)
        )
    return render(request, 'projects/task_list.html', {'tasks': tasks, 'search_query': query})


def edit_task(request, pk):
    # 1. On récupère la tâche précise grâce à son ID (pk)
    # Si l'ID n'existe pas, Django affiche une erreur 404 propre.
    task = get_object_or_404(Task, pk=pk)

    # 2. On initialise le formulaire avec les données de cette tâche (instance=task)
    if request.method == "POST":
        form = TaskCreateForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            # On ajoute un message de succès qui s'affichera sur le dashboard
            messages.success(request, f"La tâche '{task.title}' a été mise à jour avec succès !")
            return redirect('task_list')
    else:
        form = TaskCreateForm(instance=task)

    # 3. On envoie le formulaire et l'objet task au template
    return render(request, 'projects/edit_task.html', {
        'form': form,
        'task': task
    })