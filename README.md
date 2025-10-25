# 🌤️ PlateFormeMedecin - Application Hopital

Application web Flask pour consulter & prendre un rendez-vous chez un Medecin

## 📋 Fonctionnalités

- 👤 Gestion des Patients
- 📅 Prise de Rendez-vous
-  🔔 Gestion des Rendez-vous
- 👨‍⚕️ Interface Médecin/Personnel
- 🔐 Sécurité et Confidentialité
## 🚀 Installation

### 1. Cloner le projet
```bash
git clone https://github.com/kamagateaicha709-sketch/projet_flask.git
cd projet_flask
```

### 2. Créer l'environnement virtuel
```bash
python -m venv .mod
.mod\Scripts\activate
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Lancer l'application
```bash
python app.py
```

### 5. Ouvrir dans le navigateur
```
http://localhost:5000
```
**STRUCTURE

Inscription / Connexion

✅ Créer un compte Medecin
✅ Connexion sécurisée (email + mot de passe)
✅ Récupération de mot de passe
✅ Profil Medecin avec informations personnelles

Nom, prénom
Email
Specialite
mot de passe & comfirmation



Tableau de bord Medecin

✅ Voir les medecins disponible 
✅ Historique des rendez-vous passés
✅ Mes documents personnel du medecin
✅ Mes Rendez-vous 


2. 📅 Prise de Rendez-vous
Recherche de médecin/service

✅ Recherche par spécialité (cardiologue, dentiste, etc.)
✅ Recherche par nom de médecin
✅ Recherche par service (urgences, consultations, etc.)
✅ Filtre par disponibilité

Sélection du rendez-vous

✅ Calendrier avec créneaux disponibles
✅ Choix de la date
✅ Choix de l'heure
✅ Choix du type de consultation (présentiel/téléconsultation)
✅ Motif de consultation
✅ Notes additionnelles

Confirmation

✅ Récapitulatif du rendez-vous
✅ Confirmation par email
✅ Confirmation par SMS
✅ Ajout au calendrier (Google, Outlook, iCal)


3. 🔔 Gestion des Rendez-vous
Actions sur les rendez-vous

✅ Annuler un rendez-vous
✅ Reprogrammer un rendez-vous
✅ Voir les détails du rendez-vous

Notifications et rappels

✅ Rappel 24h avant par email
✅ Notification de confirmation
✅ Notification d'annulation


4. 👨‍⚕️ Interface Médecin/Personnel
Tableau de bord médecin

✅ Agenda du jour/semaine/mois
✅ Liste des patients
✅ Détails des consultations
✅ Historique médical du patient

Gestion de l'agenda

✅ Définir les créneaux de disponibilité
✅ Bloquer des créneaux (congés, urgences)
✅ Marquer un rendez-vous comme effectué
✅ Annuler un rendez-vous
✅ Notes sur la consultation


## 🛠️ Technologies
- Flask
- __pycache__/
- .mod/
- flask_session/
- .gitignore

# Modules principaux
- app.py (application principale)
- BD.py (base de données) avec mariadb
   ├──table inscription
   ├──table connexion
   ├──table prise de rendez-vous
   
- routes/
  ├── connexion.py (authentification)
  ├── prise de rendez-vous.py (rendez-vous)
  ├── doctors.py (médecins)
  └── disponibilite.py (patients)

- users (patients, médecins)
- doctors (spécialités, disponibilités)
- appointments (rendez-vous)
- specialties (spécialités médicales)
- notifications (emails, SMS)
- reviews (avis)

### Frontend

- templates/
  ├── accueil.html (accueil)
       ├── avis.html
       ├──prise de rendez-vous.html
       ├── calendar.html
       └── profile.html
  ├── connexion.html (connexion)
  ├── inscription.html (inscription)
 
- static/
  ├── css/
  ├── js/
  └── images/




## 👤 Auteur

Aicha Kamagate


