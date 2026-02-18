from django.db import models

class Universite(models.Model):
    nom = models.CharField(max_length=200)
    sigle = models.CharField(max_length=20)
    adresse = models.TextField(blank=True)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sigle} - {self.nom}"

    class Meta:
        verbose_name = "Université"
        ordering = ['nom']


class Filiere(models.Model):
    universite = models.ForeignKey(Universite, on_delete=models.CASCADE, related_name='filieres')
    nom = models.CharField(max_length=200)
    code = models.CharField(max_length=20)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.code} - {self.nom}"

    class Meta:
        verbose_name = "Filière"
        ordering = ['nom']


class Semestre(models.Model):
    SEMESTRE_CHOICES = [
        ('S1', 'Semestre 1'),
        ('S2', 'Semestre 2'),
        ('S3', 'Semestre 3'),
        ('S4', 'Semestre 4'),
        ('S5', 'Semestre 5'),
        ('S6', 'Semestre 6'),
    ]
    filiere = models.ForeignKey(Filiere, on_delete=models.CASCADE, related_name='semestres')
    nom = models.CharField(max_length=5, choices=SEMESTRE_CHOICES)
    annee_academique = models.CharField(max_length=9, help_text="Ex: 2024-2025")
    actif = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nom} - {self.filiere.code} ({self.annee_academique})"

    class Meta:
        verbose_name = "Semestre"
        unique_together = ['filiere', 'nom', 'annee_academique']


class UniteEnseignement(models.Model):
    semestre = models.ForeignKey(Semestre, on_delete=models.CASCADE, related_name='ues')
    code = models.CharField(max_length=20)
    intitule = models.CharField(max_length=200)
    credits = models.PositiveIntegerField(default=3)
    coefficient = models.DecimalField(max_digits=4, decimal_places=2, default=1.0)
    enseignant = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.code} - {self.intitule}"

    class Meta:
        verbose_name = "Unité d'Enseignement"
        verbose_name_plural = "Unités d'Enseignement"
        ordering = ['code']