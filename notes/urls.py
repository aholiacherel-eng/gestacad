from django.urls import path
from . import views

urlpatterns = [
    path('saisie/', views.saisie_notes, name='saisie-notes'),
    path('bulletin/<int:etudiant_id>/<int:semestre_id>/', views.generer_bulletin, name='bulletin'),
    path('bulletin/<int:etudiant_id>/<int:semestre_id>/pdf/', views.bulletin_pdf, name='bulletin-pdf'),
]