# 🎓 GestAcad — Système de Gestion Académique

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Django](https://img.shields.io/badge/Django-5.2-green?logo=django)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue?logo=postgresql)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.x-38bdf8?logo=tailwindcss)
![License](https://img.shields.io/badge/License-MIT-yellow)

Application web complète de gestion académique développée avec Django, dédiée aux universités et filières. Elle couvre l'ensemble du cycle de vie des données étudiantes : inscriptions, unités d'enseignement, notes et bulletins.

---

## 🚀 Fonctionnalités

- 🏛️ Gestion des **universités**, **UFR/filières** et **semestres**
- 👨‍🎓 Gestion complète des **étudiants** (CRUD + recherche + filtres)
- 📚 Gestion des **Unités d'Enseignement** (UE) avec crédits et coefficients
- 📝 **Saisie des notes** (CC + Examen) avec calcul automatique de la note finale
- 📊 **Bulletin de notes** avec moyenne générale, crédits validés, rang et décision
- 📄 **Export PDF** des bulletins
- 📈 **Tableau de bord** avec statistiques et graphiques (Chart.js)
- 🔐 **Authentification** avec gestion des rôles (Administrateur / Agent)

---

## 🛠️ Stack technique

| Couche | Technologie |
|--------|-------------|
| Backend | Python 3.11 · Django 5.2 |
| Base de données | PostgreSQL |
| Frontend | Tailwind CSS · Alpine.js · Chart.js |
| Export PDF | WeasyPrint |
| Auth | django.contrib.auth |

---

## ⚙️ Installation

### 1. Cloner le projet
```bash
git clone https://github.com/aholiacherel-eng/gestacad.git
cd gestacad
```

### 2. Créer l'environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Configurer les variables d'environnement
```bash
cp .env.example .env
# Éditer .env avec vos identifiants PostgreSQL
```

### 5. Créer la base de données
```sql
CREATE DATABASE gestion_academique;
```

### 6. Appliquer les migrations
```bash
python manage.py migrate
```

### 7. Créer un superutilisateur
```bash
python manage.py createsuperuser
```

### 8. Lancer le serveur
```bash
python manage.py runserver
```

Accès : **http://127.0.0.1:8000**

---

## 📁 Structure du projet

```
gestacad/
├── config/          # Configuration Django (settings, urls)
├── core/            # Dashboard, authentification
├── etudiants/       # Gestion des étudiants
├── academique/      # Universités, filières, semestres, UE
├── notes/           # Saisie des notes, bulletins, PDF
├── templates/       # Templates HTML (Tailwind CSS)
├── static/          # CSS et JS personnalisés
├── requirements.txt
├── .env.example
└── manage.py
```

---

## 👨‍💻 Auteur

**Aholia Wilfried Cherel**
Étudiant en Mathématiques-Informatique — Université Nangui Abrogoua

<img width="1363" height="636" alt="img1" src="https://github.com/user-attachments/assets/9f7073a5-2fe5-4fd4-9e07-5e7926ad71df" />
<img width="1355" height="636" alt="img3" src="https://github.com/user-attachments/assets/bd62c0db-469a-4030-9e06-4c43efde5e61" />
<img width="1365" height="622" alt="img2" src="https://github.com/user-attachments/assets/319521c6-3f8d-40f6-a2ce-848edcfb5e2c" />

---

## 📄 Licence

Ce projet est sous licence **MIT** — libre d'utilisation et de modification
