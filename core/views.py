from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from etudiants.models import Etudiant
from academique.models import Filiere, Semestre, UniteEnseignement
from notes.models import Note, Bulletin

@login_required
def dashboard(request):
    context = {
        'total_etudiants': Etudiant.objects.filter(statut='actif').count(),
        'total_filieres': Filiere.objects.count(),
        'total_ues': UniteEnseignement.objects.count(),
        'total_notes': Note.objects.count(),
        'etudiants_recents': Etudiant.objects.order_by('-date_inscription')[:5],
        'semestres_actifs': Semestre.objects.filter(actif=True),
    }
    return render(request, 'core/dashboard.html', context)

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Identifiants incorrects.')
    return render(request, 'core/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')