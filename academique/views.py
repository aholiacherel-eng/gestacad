from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Universite, Filiere, Semestre, UniteEnseignement
from .forms import UniversiteForm, FiliereForm, SemestreForm, UEForm

class UniversiteListView(LoginRequiredMixin, ListView):
    model = Universite
    template_name = 'academique/universite_list.html'
    context_object_name = 'universites'

class UniversiteCreateView(LoginRequiredMixin, CreateView):
    model = Universite
    form_class = UniversiteForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('universite-list')
    def form_valid(self, form):
        messages.success(self.request, "Université ajoutée.")
        return super().form_valid(form)

class UniversiteUpdateView(LoginRequiredMixin, UpdateView):
    model = Universite
    form_class = UniversiteForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('universite-list')

class FiliereListView(LoginRequiredMixin, ListView):
    model = Filiere
    template_name = 'academique/filiere_list.html'
    context_object_name = 'filieres'

    def get_queryset(self):
        return super().get_queryset().select_related('universite')

class FiliereCreateView(LoginRequiredMixin, CreateView):
    model = Filiere
    form_class = FiliereForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('filiere-list')
    def form_valid(self, form):
        messages.success(self.request, "Filière ajoutée.")
        return super().form_valid(form)

class FiliereUpdateView(LoginRequiredMixin, UpdateView):
    model = Filiere
    form_class = FiliereForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('filiere-list')

class SemestreListView(LoginRequiredMixin, ListView):
    model = Semestre
    template_name = 'academique/semestre_list.html'
    context_object_name = 'semestres'

    def get_queryset(self):
        return super().get_queryset().select_related('filiere')

class SemestreCreateView(LoginRequiredMixin, CreateView):
    model = Semestre
    form_class = SemestreForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('semestre-list')
    def form_valid(self, form):
        messages.success(self.request, "Semestre ajouté.")
        return super().form_valid(form)

class UEListView(LoginRequiredMixin, ListView):
    model = UniteEnseignement
    template_name = 'academique/ue_list.html'
    context_object_name = 'ues'

    def get_queryset(self):
        return super().get_queryset().select_related('semestre__filiere')

class UECreateView(LoginRequiredMixin, CreateView):
    model = UniteEnseignement
    form_class = UEForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('ue-list')
    def form_valid(self, form):
        messages.success(self.request, "UE ajoutée.")
        return super().form_valid(form)

class UEUpdateView(LoginRequiredMixin, UpdateView):
    model = UniteEnseignement
    form_class = UEForm
    template_name = 'academique/form.html'
    success_url = reverse_lazy('ue-list')