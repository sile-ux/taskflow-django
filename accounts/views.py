from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegisterForm
from .models import User
from projects.models import Project
from tasks.models import Task # Importation des modèles de l'autre app


# 1. VUE D'INSCRIPTION
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save() # Création de l'utilisateur
            # Si tu as un champ 'role', assure-toi qu'il est bien géré ici
            messages.success(request, f'Compte créé pour {user.username} !')
            return redirect('login')
        else:
            # Très important : cela permet de voir POURQUOI ça échoue
            messages.error(request, "Erreur lors de l'inscription. Vérifiez les données.")
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


# 2. REDIRECTION APRÈS CONNEXION
@login_required
def redirect_dashboard(request):
    """Redirige l'utilisateur vers le bon dashboard selon son rôle"""
    if request.user.role == 'ADMIN':
        return redirect('admin_dashboard')
    return redirect('member_dashboard')


# 3. DASHBOARD ADMINISTRATEUR
@login_required
def admin_dashboard(request):
    # Sécurité : vérifier que l'utilisateur est bien admin
    if request.user.role != 'ADMIN':
        return redirect('member_dashboard')

    # Récupération des données pour le template
    users = User.objects.exclude(id=request.user.id)  # Tous sauf moi
    projects = Project.objects.all()  # Tous les projets

    context = {
        'users': users,
        'projects': projects,
    }
    return render(request, 'accounts/admin_dashboard.html', context)


# 4. DASHBOARD MEMBRE
@login_required
def member_dashboard(request):
    # Sécurité : on vérifie en majuscules
    if request.user.role.upper() != 'MEMBER':
        return redirect('admin_dashboard')

    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'accounts/member_dashboard.html', {'tasks': tasks})


# 5. ACTION : CHANGER LE RÔLE (Réservé à l'Admin)
@login_required
def change_role(request, user_id):
    if request.user.role != 'ADMIN':
        return redirect('member_dashboard')

    user_to_change = get_object_or_404(User, id=user_id)

    if user_to_change.role == 'MEMBER':
        user_to_change.role = 'ADMIN'
        messages.success(request, f"Le rôle de {user_to_change.username} a été changé en Administrateur.")
    else:
        user_to_change.role = 'MEMBER'
        messages.success(request, f"Le rôle de {user_to_change.username} a été changé en Membre.")

    user_to_change.save()
    return redirect('admin_dashboard')


@login_required  # Oblige l'utilisateur à être connecté pour voir l'accueil
def home(request):
    # On récupère les données pour les afficher sur la page d'accueil
    projets_recents = Project.objects.all().order_by('-id')[:3]  # Les 3 derniers projets
    mes_taches = Task.objects.filter(assigned_to=request.user, status='TODO')

    context = {
        'projets': projets_recents,
        'taches_en_cours': mes_taches,
        'total_projets': Project.objects.count(),
    }

    return render(request, 'home.html', context)







