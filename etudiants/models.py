from django.db import models
from academique.models import Filiere, Semestre

class Etudiant(models.Model):
    GENRE_CHOICES = [('M', 'Masculin'), ('F', 'Féminin')]
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
        ('diplome', 'Diplômé'),
        ('abandonne', 'Abandonné'),
    ]

    # Identité
    matricule = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    genre = models.CharField(max_length=1, choices=GENRE_CHOICES)
    date_naissance = models.DateField()
    lieu_naissance = models.CharField(max_length=100)
    nationalite = models.CharField(max_length=100, default='Ivoirienne')
    photo = models.ImageField(upload_to='etudiants/', blank=True, null=True)

    # Contact
    email = models.EmailField(unique=True, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True)
    adresse = models.TextField(blank=True)

    # Académique
    filiere = models.ForeignKey(Filiere, on_delete=models.SET_NULL, null=True, related_name='etudiants')
    semestre_actuel = models.ForeignKey(Semestre, on_delete=models.SET_NULL, null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='actif')
    date_inscription = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.matricule} - {self.nom} {self.prenom}"

    def nom_complet(self):
        return f"{self.nom} {self.prenom}"

    class Meta:
        verbose_name = "Étudiant"
        ordering = ['nom', 'prenom']