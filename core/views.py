from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404,redirect

from projects.models import Project
from tasks.models import Task
from .forms import TaskSubmissionForm
from .models import ChatMessage


def submit_proof(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':

        form = TaskSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.status = 'DONE'
            submission.task = task
            submission.user = request.user
            submission.save()
            return redirect('member_dashboard')
    else:
        form = TaskSubmissionForm(instance=task)

    return render(request, 'core/submit_proof.html', {
        'task': task,
        'form': form
    })



def home(request):
    return render(request,'core/home.html')


@login_required
def user_home(request):
    user = request.user
    return render(request, 'core/user_home.html', {'user':user})


# Supprime les deux anciennes versions de submit_proof et garde celle-ci
@login_required
def submit_proof(request, task_id, submission=None):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = TaskSubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission.project = task.project
            submission = form.save(commit=False)
            submission.status = 'DONE'
            submission.task = task
            submission.user = request.user
            submission.save()
            # On met aussi à jour le statut de la tâche elle-même
            task.status = 'DONE'
            task.save()
            return redirect('member_dashboard')
    else:
        form = TaskSubmissionForm() # Formulaire vide pour l'upload

    return render(request, 'core/submit_proof.html', {'task': task, 'form': form})

# Ta vue chat_room est correcte maintenant avec (id=project_id)




def settings(request):
    return render(request, 'core/settings1.html')


def chat_room(request, project_id):
    # CORRECTION : On précise que le champ 'id' du modèle doit égaler la variable 'project_id'
    project = get_object_or_404(Project, id=project_id)

    # Sécurité : Vérifier si l'utilisateur est l'admin ou un membre du projet
    is_member = project.tasks.filter(assigned_to=request.user).exists()

    # Note : Assure-tu que 'dashboard_redirect' existe dans tes URLs, sinon mets 'home'
    if not (request.user.is_staff or is_member):
        return redirect('home')

    if request.method == "POST":
        content = request.POST.get('message')
        image = request.FILES.get('image')
        if content or image:
            ChatMessage.objects.create(
                project=project,
                sender=request.user,
                content=content,
                image=image
            )
        return redirect('chat_room', project_id=project_id)

    messages = project.messages.all()
    return render(request, 'core/chat_room.html', {
        'project': project,
        'messages': messages
    })
