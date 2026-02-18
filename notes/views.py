from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from .models import Note, Bulletin
from etudiants.models import Etudiant
from academique.models import Semestre, UniteEnseignement

@login_required
def saisie_notes(request):
    semestres = Semestre.objects.filter(actif=True).select_related('filiere')
    semestre_id = request.GET.get('semestre')
    etudiant_id = request.GET.get('etudiant')
    semestre = None
    etudiant = None
    notes_data = []

    if semestre_id:
        semestre = get_object_or_404(Semestre, id=semestre_id)

    if semestre_id and etudiant_id:
        etudiant = get_object_or_404(Etudiant, id=etudiant_id)
        ues = UniteEnseignement.objects.filter(semestre=semestre)

        if request.method == 'POST':
            for ue in ues:
                note_cc = request.POST.get(f'cc_{ue.id}') or None
                note_exam = request.POST.get(f'exam_{ue.id}') or None
                note, _ = Note.objects.get_or_create(etudiant=etudiant, ue=ue)
                note.note_cc = note_cc
                note.note_examen = note_exam
                note.save()
            messages.success(request, "Notes enregistrées avec succès.")
            return redirect(f'/notes/saisie/?semestre={semestre_id}&etudiant={etudiant_id}')

        for ue in ues:
            note = Note.objects.filter(etudiant=etudiant, ue=ue).first()
            notes_data.append({'ue': ue, 'note': note})

    etudiants = Etudiant.objects.filter(semestre_actuel__id=semestre_id) if semestre_id else []

    return render(request, 'notes/saisie.html', {
        'semestres': semestres,
        'semestre': semestre,
        'etudiant': etudiant,
        'etudiants': etudiants,
        'notes_data': notes_data,
    })

@login_required
def generer_bulletin(request, etudiant_id, semestre_id):
    etudiant = get_object_or_404(Etudiant, id=etudiant_id)
    semestre = get_object_or_404(Semestre, id=semestre_id)
    bulletin, _ = Bulletin.objects.get_or_create(etudiant=etudiant, semestre=semestre)
    bulletin.calculer()

    # Calcul du rang
    tous_bulletins = Bulletin.objects.filter(semestre=semestre).order_by('-moyenne_generale')
    for i, b in enumerate(tous_bulletins, 1):
        b.rang = i
        Bulletin.objects.filter(pk=b.pk).update(rang=i)
    bulletin.refresh_from_db()

    notes = Note.objects.filter(etudiant=etudiant, ue__semestre=semestre).select_related('ue')

    return render(request, 'notes/bulletin.html', {
        'etudiant': etudiant,
        'semestre': semestre,
        'bulletin': bulletin,
        'notes': notes,
    })

@login_required
def bulletin_pdf(request, etudiant_id, semestre_id):
    from django.template.loader import render_to_string
    try:
        from weasyprint import HTML
        etudiant = get_object_or_404(Etudiant, id=etudiant_id)
        semestre = get_object_or_404(Semestre, id=semestre_id)
        bulletin = get_object_or_404(Bulletin, etudiant=etudiant, semestre=semestre)
        notes = Note.objects.filter(etudiant=etudiant, ue__semestre=semestre).select_related('ue')
        html_string = render_to_string('notes/bulletin_pdf.html', {
            'etudiant': etudiant,
            'semestre': semestre,
            'bulletin': bulletin,
            'notes': notes,
        })
        pdf = HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf()
        response = HttpResponse(pdf, content_type='application/pdf')
        response['Content-Disposition'] = f'filename="bulletin_{etudiant.matricule}_{semestre.nom}.pdf"'
        return response
    except ImportError:
        messages.error(request, "WeasyPrint non installé.")
        return redirect('bulletin', etudiant_id=etudiant_id, semestre_id=semestre_id)