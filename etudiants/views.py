from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Etudiant
from .forms import EtudiantForm

class EtudiantListView(LoginRequiredMixin, ListView):
    model = Etudiant
    template_name = 'etudiants/list.html'
    context_object_name = 'etudiants'
    paginate_by = 15

    def get_queryset(self):
        qs = super().get_queryset().select_related('filiere')
        q = self.request.GET.get('q')
        filiere = self.request.GET.get('filiere')
        statut = self.request.GET.get('statut')
        if q:
            qs = qs.filter(nom__icontains=q) | qs.filter(matricule__icontains=q) | qs.filter(prenom__icontains=q)
        if filiere:
            qs = qs.filter(filiere__id=filiere)
        if statut:
            qs = qs.filter(statut=statut)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        from academique.models import Filiere
        ctx['filieres'] = Filiere.objects.all()
        ctx['statuts'] = Etudiant.STATUT_CHOICES
        return ctx

class EtudiantCreateView(LoginRequiredMixin, CreateView):
    model = Etudiant
    form_class = EtudiantForm
    template_name = 'etudiants/form.html'
    success_url = reverse_lazy('etudiant-list')

    def form_valid(self, form):
        messages.success(self.request, "Étudiant ajouté avec succès.")
        return super().form_valid(form)

class EtudiantDetailView(LoginRequiredMixin, DetailView):
    model = Etudiant
    template_name = 'etudiants/detail.html'
    context_object_name = 'etudiant'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        from notes.models import Bulletin
        ctx['bulletins'] = Bulletin.objects.filter(etudiant=self.object).select_related('semestre')
        ctx['notes'] = self.object.notes.select_related('ue').order_by('ue__semestre')
        return ctx

class EtudiantUpdateView(LoginRequiredMixin, UpdateView):
    model = Etudiant
    form_class = EtudiantForm
    template_name = 'etudiants/form.html'
    success_url = reverse_lazy('etudiant-list')

    def form_valid(self, form):
        messages.success(self.request, "Étudiant modifié avec succès.")
        return super().form_valid(form)

class EtudiantDeleteView(LoginRequiredMixin, DeleteView):
    model = Etudiant
    template_name = 'etudiants/confirm_delete.html'
    success_url = reverse_lazy('etudiant-list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Étudiant supprimé.")
        return super().delete(request, *args, **kwargs)