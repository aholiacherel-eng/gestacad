from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from etudiants.models import Etudiant
from academique.models import UniteEnseignement, Semestre

class Note(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE, related_name='notes')
    ue = models.ForeignKey(UniteEnseignement, on_delete=models.CASCADE, related_name='notes')
    note_cc = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
        null=True, blank=True, verbose_name="Contrôle Continu"
    )
    note_examen = models.DecimalField(
        max_digits=5, decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
        null=True, blank=True, verbose_name="Examen"
    )
    note_finale = models.DecimalField(
        max_digits=5, decimal_places=2,
        null=True, blank=True, verbose_name="Note Finale"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def calculer_note_finale(self):
        if self.note_cc is not None and self.note_examen is not None:
            return round(float(self.note_cc) * 0.4 + float(self.note_examen) * 0.6, 2)
        elif self.note_examen is not None:
            return float(self.note_examen)
        return None

    def save(self, *args, **kwargs):
        self.note_finale = self.calculer_note_finale()
        super().save(*args, **kwargs)

    def mention(self):
        if self.note_finale is None:
            return '-'
        n = float(self.note_finale)
        if n >= 16: return 'Très Bien'
        if n >= 14: return 'Bien'
        if n >= 12: return 'Assez Bien'
        if n >= 10: return 'Passable'
        return 'Insuffisant'

    def is_valide(self):
        return self.note_finale is not None and float(self.note_finale) >= 10

    class Meta:
        unique_together = ['etudiant', 'ue']
        verbose_name = "Note"


class Bulletin(models.Model):
    etudiant = models.ForeignKey(Etudiant, on_delete=models.CASCADE, related_name='bulletins')
    semestre = models.ForeignKey(Semestre, on_delete=models.CASCADE)
    moyenne_generale = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    total_credits = models.PositiveIntegerField(default=0)
    credits_valides = models.PositiveIntegerField(default=0)
    rang = models.PositiveIntegerField(null=True, blank=True)
    decision = models.CharField(max_length=50, blank=True)
    genere_le = models.DateTimeField(auto_now=True)

    def calculer(self):
        notes = Note.objects.filter(
            etudiant=self.etudiant,
            ue__semestre=self.semestre
        ).select_related('ue')

        total_coeff = 0
        total_points = 0
        credits_valides = 0
        total_credits = 0

        for note in notes:
            if note.note_finale is not None:
                coeff = float(note.ue.coefficient)
                total_points += float(note.note_finale) * coeff
                total_coeff += coeff
                total_credits += note.ue.credits
                if float(note.note_finale) >= 10:
                    credits_valides += note.ue.credits

        if total_coeff > 0:
            self.moyenne_generale = round(total_points / total_coeff, 2)

        self.total_credits = total_credits
        self.credits_valides = credits_valides

        mg = float(self.moyenne_generale) if self.moyenne_generale else 0
        if mg >= 10:
            self.decision = 'Admis'
        else:
            self.decision = 'Ajourné'

        self.save()
        return self

    class Meta:
        unique_together = ['etudiant', 'semestre']
        verbose_name = "Bulletin"