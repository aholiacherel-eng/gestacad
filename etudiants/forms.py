from django import forms
from .models import Etudiant

class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = [
            'matricule', 'nom', 'prenom', 'genre',
            'date_naissance', 'lieu_naissance', 'nationalite',
            'email', 'telephone', 'adresse',
            'filiere', 'semestre_actuel', 'statut', 'photo'
        ]
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
            'adresse': forms.Textarea(attrs={'rows': 3}),
        }