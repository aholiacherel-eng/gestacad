from django import forms
from .models import Universite, Filiere, Semestre, UniteEnseignement

class UniversiteForm(forms.ModelForm):
    class Meta:
        model = Universite
        fields = ['nom', 'sigle', 'adresse', 'logo']

class FiliereForm(forms.ModelForm):
    class Meta:
        model = Filiere
        fields = ['universite', 'nom', 'code', 'description']

class SemestreForm(forms.ModelForm):
    class Meta:
        model = Semestre
        fields = ['filiere', 'nom', 'annee_academique', 'actif']

class UEForm(forms.ModelForm):
    class Meta:
        model = UniteEnseignement
        fields = ['semestre', 'code', 'intitule', 'credits', 'coefficient', 'enseignant']