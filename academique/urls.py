from django.urls import path
from . import views

urlpatterns = [
    # Universités
    path('universites/', views.UniversiteListView.as_view(), name='universite-list'),
    path('universites/nouveau/', views.UniversiteCreateView.as_view(), name='universite-create'),
    path('universites/<int:pk>/modifier/', views.UniversiteUpdateView.as_view(), name='universite-update'),
    # Filières
    path('filieres/', views.FiliereListView.as_view(), name='filiere-list'),
    path('filieres/nouveau/', views.FiliereCreateView.as_view(), name='filiere-create'),
    path('filieres/<int:pk>/modifier/', views.FiliereUpdateView.as_view(), name='filiere-update'),
    # Semestres
    path('semestres/', views.SemestreListView.as_view(), name='semestre-list'),
    path('semestres/nouveau/', views.SemestreCreateView.as_view(), name='semestre-create'),
    # UE
    path('ues/', views.UEListView.as_view(), name='ue-list'),
    path('ues/nouveau/', views.UECreateView.as_view(), name='ue-create'),
    path('ues/<int:pk>/modifier/', views.UEUpdateView.as_view(), name='ue-update'),
]